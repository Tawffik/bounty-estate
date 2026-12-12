fetched 2026-12-12 by this task agent, public source, no request to a target host (recorded in `_knowledge/sources/SOURCES.md`, X135)

published 2026-10-30, updated 2026-11-16

[1] bugs.exposed, "The OAuth Code Apigee Let Me Choose" - Nikita Markevich
https://bugs.exposed/posts/apigee-external-oauth-artifact-fixation

The OAuth Code Apigee Let Me Choose — bugs.exposed

# The OAuth Code Apigee Let Me Choose

Apigee imported attacker-chosen OAuth codes and tokens from ordinary form parameters even when no external artifact was configured.

![](https://bugs.exposed/assets/identity/nikita-markevich-128.webp)

Nikita Markevich

Published Oct 30, 2026 Updated Nov 16· 9 min· Complexity

Research details · Patched

Product

Google Cloud Apigee

Affected versions

1-17-0-apigee-6

Patch status

Patched

Bounty

Not awarded

Reported

Apr 9, 2026

Series

Apigee OAuth Research

An authorization server is supposed to choose its authorization codes. A client may carry a code through a redirect and exchange it later, but it does not get to decide what that code is. That rule is so basic that it usually disappears into the wallpaper of an OAuth review.

## How Apigee normally chooses the code

Apigee is an API gateway. A customer exposes an HTTP endpoint as an API proxy, then adds policies that run as the request passes through it. One of those policies, `OAuthV2`, lets the proxy act as an OAuth authorization server: depending on its configured operation, it can create an authorization code, exchange that code for tokens, refresh a token, or verify a bearer token before allowing an API call through.

In the ordinary authorization-code flow, Apigee creates a random code and stores the OAuth data associated with it. The browser carries that opaque value back to the client, and the client later presents it to the token endpoint. Apigee uses the code to recover the stored authorization and issue tokens. The code is therefore more than a random receipt: it is the identifier that joins the authorization performed in the browser to the later token exchange.

Apigee also supports a less common arrangement: it can import codes and tokens created by another authorization system. Rather than replace that system, an Apigee proxy can call it, validate its response, extract the returned value into a flow variable, and ask `OAuthV2` to store that value with Apigee's token metadata. The relevant policy element names the variable explicitly:

```
<ExternalAuthorizationCode>external.idp.authorization_code</ExternalAuthorizationCode>
```

That explicit reference is the source-selection decision. A proxy author may point it at a value prepared by earlier policy logic—or even deliberately at a request variable—but the choice belongs in the policy configuration. Without the element, no caller-controlled form field has been selected as the external code source.

There is another setting with a confusingly broad name: `ExternalAuthorization`. I initially read it as the master switch for this whole feature. It is not. It decides whether the policy performs its normal client-credential validation or relies on an external validation result prepared by the proxy. Even in the external mode, Apigee still requires a known, valid client ID. The elements `ExternalAuthorizationCode`, `ExternalAccessToken`, and `ExternalRefreshToken` separately choose the source of each imported artifact.

My test policy left `ExternalAuthorization` false, so Apigee still checked client credentials. More importantly, it did not contain any of the three artifact elements. There was no configured flow variable from which an external code or token could come. This should have been a completely ordinary, Apigee-generated OAuth flow.

## A form field chose the code instead

I was tracing the decompiled `OAuthV2` implementation when I noticed the name `external_auth_code` surviving even when `ExternalAuthorizationCode` was absent. Before following it through another stack of methods, I tried the laziest possible test: send that name as a normal form parameter and give it a value that would be impossible to mistake for a generated code.

On runtime `1-17-0-apigee-6`, I added `external_auth_code=attacker-chosen-code` to an otherwise valid authorization request. The policy was not configured to import a code. I expected the extra field to be ignored, or at least rejected.

The redirect came back with my value:

```
Location: https://client.example/callback?code=attacker-chosen-code&state=...
```

That was the moment the finding became interesting. Apigee had processed a valid authorization request, but the identifier leaving the authorization endpoint was one I had supplied on the way in.

The result alone did not tell me whether I had stumbled into a documented default, a leftover compatibility path, or a value that would disappear before persistence. I needed to answer one concrete question: how did a public form field reach a slot intended for a flow variable selected by the proxy author?

## An absent source became a request lookup

The chain crossed three layers: policy initialization, request handling, and OAuth persistence. The code tour contains the complete decompiled files from the tested runtime; each step jumps to the lines that move the value forward.

The fallback key is external_auth_code

1

OAuthStepConstants.EXTERNAL_AUTH_CODE

OAuthStepConstants.java java Copy file

27` public static final String CLIENT_SECRET = "client_secret";`

28` public static final String USERNAME = "username";`

29` public static final String VERIFY_API_KEY_PREFIX = "verifyapikey.";`

30` public static final String GET_APIPRODUCT_PREFIX = "getapiproduct.";`

31` public static final String EXTERNAL_ACCESS_TOKEN = "external_access_token";`

32` public static final String EXTERNAL_REFRESH_TOKEN = "external_refresh_token";`

33` public static final String EXTERNAL_AUTH_CODE = "external_auth_code";`

EXTERNAL_AUTH_CODE is the literal string external_auth_code.

1 / 9

34` public static final String STORE_TOKEN = "store_token";`

35` public static final String ACCESS_TOKEN_TYPE = "accesstoken";`

36` public static final String REFRESH_TOKEN_TYPE = "refreshtoken";`

37` public static final String DEVELOPER_ID = "developer.id";`

38` public static final String DEVELOPER_APP_ID = "developer.app.id";`

Read all steps and source files

1. The fallback key is external_auth_code

`OAuthStepConstants.java:33`

OAuthStepConstants.EXTERNAL_AUTH_CODE

Line 33: EXTERNAL_AUTH_CODE is the literal string external_auth_code.
2. The authorization step creates the resolver

`GenerateAuthorizationCodeExecution.java:41`

GenerateAuthorizationCodeExecution

Line 41: The call site supplies both the optional policy element and the fixed external_auth_code fallback name.
3. An absent source selects the map lookup

`AbstractOAuthStepExecution.java:710, 711, 713`

GenerateAuthorizationCodeExecution → AbstractOAuthStepExecution.buildRef

Line 710: A configured policy element becomes an explicit flow-variable reference.

Line 713: When that element is absent, buildRef passes the fallback name to forKeyFromMap.
4. The resolver reads the named map entry

`RefOrValue.java:79`

GenerateAuthorizationCodeExecution → AbstractOAuthStepExecution.buildRef → RefOrValue.forKeyFromMap

Line 79: The resolver returns map.get(key); its caller decides which map supplies the value.
5. The request form becomes the map

`GenerateAuthorizationCodeExecution.java:50`

GenerateAuthorizationCodeExecution.execute

Line 50: formParameters comes directly from the incoming authorization request.
6. The external-code resolver reads that form

`GenerateAuthorizationCodeExecution.java:58`

GenerateAuthorizationCodeExecution.execute

Line 58: The resolver keyed by external_auth_code now runs against the request-controlled form map.
7. A supplied code replaces random generation

`OAuth2RuntimeServiceImpl.java:229, 230, 231, 232`

OAuth2RuntimeServiceImpl.createAuthorizationCode

Line 229: Persistence distinguishes only between a non-null external code and no external code.

Line 230: A supplied value becomes the stored authorization code.

Line 232: Random generation runs only when the external field is null.
8. The token paths build the same fallbacks

`GenerateAccessTokenExecution.java:48, 49`

GenerateAccessTokenExecution

Line 48: The access-token resolver receives the fixed external_access_token fallback key.

Line 49: The refresh-token resolver receives external_refresh_token in the same way.
9. The flag does not guard either resolver

`GenerateAccessTokenExecution.java:72, 73, 74`

GenerateAccessTokenExecution.execute

Line 72: ExternalAuthorization is recorded separately from artifact source selection.

Line 73: The access-token resolver runs against formParameters.

Line 74: The refresh-token resolver runs against that same request map.

GenerateAuthorizationCodeExecution.java

```
    protected GenerateAuthorizationCodeExecution(OAuthV2StepDefinition stepDefinition) {
        super(stepDefinition);
        this.expiryResolver = ExpiryResolver.createResolver(stepDefinition.getExpiresIn());
        this.isRFCComplianceEnabled = stepDefinition.isRFCComplianceEnabled();
        this.responseTypeRef = buildRef(stepDefinition.getResponseType(), "response_type");
        this.stateRef = buildRef(stepDefinition.getState(), "state");
        this.externalAuthorizationCode = buildRef(stepDefinition.getExternalAuthorizationCode(), OAuthStepConstants.EXTERNAL_AUTH_CODE);
        this.attributeFilter = CustomAttributeFilter.forAttributes(stepDefinition.getCustomAttributes());
    }

    @Override // com.apigee.flow.execution.spi.Execution
    public ExecutionResult execute(MessageContext messageContext, ExecutionContext executionContext) {
        StepFlowInfo stepFlowInfo = createStepFlowInfo(messageContext);
        RequestParameters requestParameters = fetchQueryParamsAndFormParams(messageContext);
        Map<String, String> queryParameters = requestParameters.getQueryParameters();
        Map<String, String> formParameters = requestParameters.getFormParameters();
        OAuthClientContext clientContext = new OAuthClientContext();
        DebugContext debugContext = ((InternalExecutionContext) executionContext).getDebugContext();
        clientContext.setResponseType(this.responseTypeRef.resolve(messageContext, queryParameters));
        logger.debug("(%s) : Generating authorization code", this.stepName);
        populateOauthServiceContext(clientContext, queryParameters, messageContext);
        clientContext.setExpiresIn(this.expiryResolver.resolve(messageContext));
        clientContext.setState(this.stateRef.resolve(messageContext, queryParameters));
        clientContext.setExternalAuthorizationCode(this.externalAuthorizationCode.resolve(messageContext, formParameters));
        clientContext.setStoreToken(this.storeToken);
        if (clientContext.getStoreToken()) {
            checkExternalTokenLengthLimit(clientContext.getExternalAuthorizationCode());
        }
        OAuthResult result = this.oAuthService.generateAuthorizationCode(this.oAuthServiceContext, clientContext, debugContext);
        this.attributeFilter.filter(result.getAuthorizationCodeAttributes());
        populateVariables(messageContext, result.getClientAttributes());
        populateVariables(messageContext, result.getAuthorizationCodeAttributes());
        executePostOAuthProcessing(messageContext, executionContext, result);
        markStatus(messageContext, stepFlowInfo, result);
        return ExecutionResult.SUCCESS;
    }
```

OAuthStepConstants.java

```
    public static final String CLIENT_SECRET = "client_secret";
    public static final String USERNAME = "username";
    public static final String VERIFY_API_KEY_PREFIX = "verifyapikey.";
    public static final String GET_APIPRODUCT_PREFIX = "getapiproduct.";
    public static final String EXTERNAL_ACCESS_TOKEN = "external_access_token";
    public static final String EXTERNAL_REFRESH_TOKEN = "external_refresh_token";
    public static final String EXTERNAL_AUTH_CODE = "external_auth_code";
    public static final String STORE_TOKEN = "store_token";
    public static final String ACCESS_TOKEN_TYPE = "accesstoken";
    public static final String REFRESH_TOKEN_TYPE = "refreshtoken";
    public static final String DEVELOPER_ID = "developer.id";
    public static final String DEVELOPER_APP_ID = "developer.app.id";
```

AbstractOAuthStepExecution.java

```
    public static RefOrValue buildRef(String variable, String constantName) {
        if (StringUtils.isNotEmpty(variable)) {
            return RefOrValue.forReference(variable);
        }
        return RefOrValue.forKeyFromMap((String) Preconditions.checkNotNull(constantName));
    }
```

RefOrValue.java

```
    public static RefOrValue forKeyFromMap(String key) {
        ResolutionFunction<MessageContext, Map<String, String>> resolverFunction = (messageContext, map) -> {
            return (String) map.get(key);
        };
        return new RefOrValue(false, key, resolverFunction);
    }
```

OAuth2RuntimeServiceImpl.java

```
    @Override // com.apigee.oauth.v2.persistence.OAuth2RuntimeService
    public AuthorizationCode createAuthorizationCode(OAuthRuntimePolicyContext oauthContext, AuthorizationCode authorizationCode, DebugContext context) {
        if (isDebugEnabled(context)) {
            Point point = new Oauth2ServicePoint(authorizationCode);
            dispatchToDebugService(point, context);
        }
        ResourceUtil.validateExpiresIn(authorizationCode);
        if (authorizationCode.getClientId() == null) {
            throw new KeyManagementApiException(ErrorCodes.OAUTH20_MANDATORY_CLIENT_ID, new Object[0]);
        }
        ConsumerKeyStatus keyStatus = validateClientId(authorizationCode.getClientId(), true);
        AppCredential appCredential = this.persistenceAdapter.getCredential(authorizationCode.getClientId());
        if (appCredential == null) {
            throw new KeyManagementApiException(ErrorCodes.OAUTH20_INVALID_CLIENT_ID, authorizationCode.getClientId());
        }
        authorizationCode.setOrganizationName(oauthContext.getOrganizationName());
        if (authorizationCode.getExternalAuthorizationCode() != null) {
            authorizationCode.setCode(authorizationCode.getExternalAuthorizationCode());
        } else {
            generateAuthorizationCodeValue(authorizationCode, keyStatus.getAppCredential().getOrganizationName());
        }
        long issuedTime = System.currentTimeMillis();
        authorizationCode.setIssuedAt(Long.valueOf(issuedTime));
        setExpirationForOAuth2Entities(authorizationCode, this.kmsConfiguration.getMinAuthCodeExpiryTimeInMillis(), this.kmsConfiguration.getAuthCodeExpiryTimeInMillis(), this.kmsConfiguration.getAuthCodeExpiryTimeInMillis());
        authorizationCode.setCreatedAt(Long.valueOf(issuedTime));
        authorizationCode.setLastModifiedAt(Long.valueOf(issuedTime));
        authorizationCode.setStatus(AuthorizationCode.AUTHORIZATION_CODE_STATUS.active.toString());
        String validScope = getValidScope(authorizationCode.getScope(), keyStatus.getAppCredential());
        authorizationCode.setScope(validScope);
        if (authorizationCode.getStoreToken()) {
            this.persistenceAdapter.storeAuthorizationCode(authorizationCode);
        }
        if (isDebugEnabled(context)) {
            Point point2 = new Oauth2ServicePoint(authorizationCode);
            dispatchToDebugService(point2, context);
        }
        return authorizationCode;
    }
```

GenerateAccessTokenExecution.java

```
    protected GenerateAccessTokenExecution(OAuthV2StepDefinition stepDefinition) {
        super(stepDefinition);
        this.isExternalAuthorization = stepDefinition.isExternalAuthorization();
        this.isRFCComplianceEnabled = stepDefinition.isRFCComplianceEnabled().booleanValue();
        this.isEnforceStrictCallbackURIEnforced = stepDefinition.isEnforceStrictCallbackURIEnforced();
        this.grantTypeValidator = GrantTypeValidator.forTypes(stepDefinition.getSupportedGrantTypes());
        this.grantTypeRef = buildRef(stepDefinition.getGrantType(), "grant_type");
        this.responseTypeRef = buildRef(stepDefinition.getResponseType(), "response_type");
        this.codeRef = buildRef(stepDefinition.getCode(), "code");
        this.userRef = buildRef(stepDefinition.getUserName(), "username");
        this.passwordRef = buildRef(stepDefinition.getPassWord(), "password");
        this.accessTokenRef = buildRef(stepDefinition.getExternalAccessToken(), OAuthStepConstants.EXTERNAL_ACCESS_TOKEN);
        this.refreshTokenRef = buildRef(stepDefinition.getExternalRefreshToken(), OAuthStepConstants.EXTERNAL_REFRESH_TOKEN);
        this.attributeFilter = CustomAttributeFilter.forAttributes(stepDefinition.getCustomAttributes());
    }

    @Override // com.apigee.flow.execution.spi.Execution
    public ExecutionResult execute(MessageContext messageContext, ExecutionContext executionContext) {
        OAuthResult result;
        StepFlowInfo stepFlowInfo = createStepFlowInfo(messageContext);
        RequestParameters requestParameters = fetchQueryParamsAndFormParams(messageContext);
        Map<String, String> queryParameters = requestParameters.getQueryParameters();
        Map<String, String> formParameters = requestParameters.getFormParameters();
        OAuthClientContext clientContext = new OAuthClientContext();
        String grantType = this.grantTypeRef.resolve(messageContext, formParameters);
        clientContext.setResponseType(this.responseTypeRef.resolve(messageContext, queryParameters));
        clientContext.setGrantType(grantType);
        clientContext.setEnforceStrictCallbackURIEnforced(this.isEnforceStrictCallbackURIEnforced);
        clientContext.setRfcCompliant(this.isRFCComplianceEnabled);
        logger.debug("Generating access token");
        populateOauthServiceContext(clientContext, formParameters, messageContext);
        populateOauthServiceContextForAccessToken(clientContext, formParameters, messageContext);
        clientContext.setCode(this.codeRef.resolve(messageContext, formParameters));
        clientContext.setUsername(this.userRef.resolve(messageContext, formParameters));
        clientContext.setPassword(this.passwordRef.resolve(messageContext, formParameters));
        clientContext.setExternalAuthorization(((OAuthV2StepDefinition) this.stepDefinition).isExternalAuthorization());
        clientContext.setAccessToken(this.accessTokenRef.resolve(messageContext, formParameters));
        clientContext.setExternalRefreshToken(this.refreshTokenRef.resolve(messageContext, formParameters));
        clientContext.setStoreToken(this.storeToken);
        clientContext.setAccessTokenFormat(AccessTokenFormat.OPAQUE_TOKEN);
        if (clientContext.getStoreToken()) {
            checkExternalTokenLengthLimit(clientContext.getAccessToken());
            checkExternalTokenLengthLimit(clientContext.getExternalRefreshToken());
        }
        clientContext.setExternalAuthorization(this.isExternalAuthorization);
        clientContext.setExternalAuthorized(StringUtils.equalsIgnoreCase(messageContext.getVariableAsString(OAuthStepConstants.EXTERNAL_AUTHORIZATION_STATUS), "true"));
        extractClientDetails(formParameters, getAuthHeader(messageContext.getRequestMessage()), clientContext.isExternalAuthorization(), clientContext);
        if (grantType != null && !this.grantTypeValidator.isValidGrantType(grantType)) {
            result = new OAuthResult(OAuthResult.ResultType.ACCESS_TOKEN_GRANT_AUTH_CODE, HTTPStatus.BAD_REQUEST.code, OAuthServiceImpl.INVALID_REQUEST_ERROR_CODE, "Unsupported grant type : " + grantType);
        } else {
            try {
                result = this.oAuthService.generateAccessToken(this.oAuthServiceContext, clientContext, ((InternalExecutionContext) executionContext).getDebugContext());
            } catch (UncheckedException ex) {
                populateVariables(messageContext, (OAuthV2StepDefinition) this.stepDefinition, ex.getCode(), ex.getMessage());
                throw ex;
            }
        }
        this.attributeFilter.filter(result.getAccessTokenAttributes());
        populateVariables(messageContext, result.getClientAttributes());
        populateAccessTokenVariables(messageContext, result.getAccessTokenAttributes(), OAuthStepConstants.ACCESS_TOKEN_ATTRIBUTES_PREFIX);
        executePostOAuthProcessing(messageContext, executionContext, result, this.isRFCComplianceEnabled);
        markStatus(messageContext, stepFlowInfo, result);
        return ExecutionResult.SUCCESS;
    }
```

The authorization step created its resolver unconditionally and passed `OAuthStepConstants.EXTERNAL_AUTH_CODE` as the fallback name. That constant contains the literal string `external_auth_code`. `buildRef()` then changed the meaning of an absent policy element: instead of “no external code,” it passed that string to the map-key resolver.

The execution path crossed the trust boundary. `GenerateAuthorizationCodeExecution` resolved that key against the incoming form, so a source that the proxy author had never selected became request-controlled input. Both the configured flow variable and the fallback form value then arrived in the same `externalAuthorizationCode` field.

The persistence layer had one last chance to distinguish them. It checked only whether that field was null. My form value was already labelled “external,” so Apigee stored it unchanged and never called the random generator.

The access- and refresh-token paths were not merely similar by name. Their constructor built the same fallback resolvers, while request processing resolved them independently of the `ExternalAuthorization` flag. The fixed keys changed to `external_access_token` and `external_refresh_token`; the trust decision did not.

The canary had now travelled from an unconfigured map lookup, through the request form, into persistent OAuth state. I could choose the identifier. The next question was whether Apigee would attach a real user's authorization to it and let the known code complete a real exchange.

## The chosen code carried the victim's identity

For the first end-to-end test I built a small authorization endpoint, a token endpoint, and an identity endpoint. The identity endpoint verified the resulting access token and returned the test `end_user` stored behind it. That gave me a direct way to distinguish “Apigee echoed my string” from “Apigee accepted my string as an OAuth credential.”

I chose an authorization code, then had the victim test account submit the authorization request while signed in. Apigee returned that same code and stored the victim's authorization behind it. Exchanging the known code produced an access token whose `end_user` was the victim.

The simplest proof used a client where I controlled the complete OAuth flow. A real confidential web application raised a harder objection. Its client secret stays on the server, and PKCE ties the code exchange to a verifier that never appears in the browser. Knowing the code should not give an attacker either value.

Fair question. I built that version too.

The application used a backend for frontend. I began a normal login in the attacker's browser. The BFF created the transaction, stored the state and PKCE verifier server-side, set a transaction cookie, and returned an authorization request containing the matching state and code challenge. At this point the attacker merely owned a valid login attempt.

Instead of submitting that request myself, I placed its public parameters into a cross-origin form for the victim. I preserved the attacker's state and PKCE code challenge, and added the chosen `external_auth_code`. The victim submitted the form while authenticated to the test SSO system.

Apigee then assembled a code record from three different owners: the attacker had chosen the code, the victim supplied the authenticated identity, and the code challenge belonged to the attacker's BFF transaction.

The first callback reached the BFF through the victim's browser. The BFF rejected it because that browser did not have the attacker's transaction cookie. Good! The rejection showed that the application's state handling was doing its job. It did not invalidate the authorization code stored by Apigee.

The attacker already knew that code and still owned the original browser transaction. Opening the callback there gave the BFF the expected cookie and state. The BFF supplied its own client secret and the PKCE verifier it had stored at the beginning. The verifier matched the challenge attached to the chosen code, so Apigee returned tokens for the victim identity and the BFF created the attacker's application session as the victim.

The confidential-client chain

Zoom out

100%

Zoom in Fit Enlarge diagram

Every control around the confidential client behaved as designed. The victim's callback was rejected. The client secret never entered either browser. State matched only in the attacker-owned transaction, and PKCE allowed only the party holding its verifier to redeem the code. The attacker was that party. The broken assumption sat one step earlier: Apigee had allowed the request to choose the identifier that joined the victim's authorization to the attacker's transaction.

The attack still required a usable authorization flow and a victim who submitted the authorization request while signed in. Supplying the form parameter alone did not authenticate anyone. What it supplied was the join key; the normal login and code exchange supplied everything around it.

## The fallback was not limited to codes

Once the authorization-code path was clear, I checked the neighboring artifact resolvers. Access and refresh tokens used the same `buildRef()` fallback, with their own fixed form keys. I tested them with an identity endpoint rather than assuming that accepting a string meant accepting its ownership.

Access-token fixation. In an implicit flow, where the authorization endpoint returns an access token directly, I supplied `external_access_token` before the victim authorized. Apigee returned that exact opaque value, and presenting it to the identity endpoint resolved to the victim test account. This was the same shape as the code result: choose an identifier first, let Apigee attach the victim later.

Access-token rebinding. I began with a known access-token value associated with the victim test account. Supplying that value during an authorization-code exchange under the attacker test account caused the identity endpoint to resolve the same string to the attacker afterwards. No new predictable token was needed; the existing identifier acquired a different owner.

Refresh-token rebinding. I repeated the before-and-after check with `external_refresh_token`. A refresh token that initially represented the victim became attached to attacker context, and refreshing it later produced an attacker-context access token.

Those last two results are why I distinguish fixation from rebinding. Fixation chooses the identifier before Apigee stores the identity. Rebinding starts with an identifier that already exists and changes the identity behind it. The unsafe input source was the same, but the OAuth operation determined what persistence did with the value.

The rebinding tests included one unglamorous complication: cache. Token metadata could remain on an Apigee runtime node after the backing record changed. I either retried against another node or waited through the documented 180-second cache period before trusting the identity result. OAuth research occasionally means staring at a clock while a cache finishes lying to you.

Static inspection showed another refresh-token route during an authorization-code exchange. I did not include it in the live proof because it required influence over the exchange request itself. It remains a code-supported variant, separate from the three behaviors I reproduced.

## “Not configured” was still a source

The line I kept coming back to was not in a random-number generator or an OAuth cryptographic check. It was the generic fallback in `buildRef()`. When the proxy author named a flow variable, the helper read that explicit source. When the author named nothing, the helper did not stop. It looked in the caller's form under a conventional key.

That small default erased the distinction between an artifact imported deliberately by proxy logic and one volunteered by the HTTP client. Everything after it behaved consistently: the OAuth context carried a non-null external value, persistence honoured it, state matched, and PKCE verified the attacker's transaction.

I like this bug because none of the controls that usually attract attention had to be broken. The code was random when Apigee generated it. The client secret stayed secret. PKCE verified the correct verifier. The interesting question was earlier and much less glamorous: when a security-sensitive setting is absent, does the operation stop—or does some fallback quietly choose a new source?

Disclosure timeline

1. Apr 9, 2026 Reported attacker-controlled external OAuth artifact handling on runtime 1-17-0-apigee-6
2. May 13, 2026 Submitted a confidential-client BFF proof of concept with PKCE

References

- Apigee OAuthV2 policy reference 
- Using third-party OAuth tokens
