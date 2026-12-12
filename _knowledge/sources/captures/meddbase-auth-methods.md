fetched 2026-12-07 by the clinical-knowledge lane, public source.
source: Meddbase API documentation, Patient Portal API, Authentication section (rendered from the public docs repository)
url: https://meddbase.github.io/meddbase-apis/patient-portal-api/authentication/authentication
note: the seven method pages the clinical rows cite, concatenated; the client-authentication page is a separate capture.


---

## authentication

---
layout: page
title: Authentication
nav_order: 3
parent: Patient Portal API
---

# Authentication

This section describes how the client can open and close a security context and how the client can register a new patient on the Meddbase server.


---

## authentication-token

---
layout: page
title: Authentication Token
nav_order: 1
parent: Authentication
---

# Authentication Token

The authentication token needs to be included in every request sent to the API gateway while the user is logged-in. The token is a unique string generated for the current logged-in session. It changes on login/logout and expires together with the session if the session is not accessed for a lengthy period.

The only way to get the token is from the response of the [Login](../authentication/login) request and it is mandatory for all methods where the user is logged-in.

If the passed token is not valid, an Invalid Token exception (see [Error handling](../error-handling/error-handling)) is thrown.

One of the purposes of the token is to protect against the Cross-Site Request Forgery (CSRF).

Note that you do not need to manage the authentication token if you use our API Javascript library. It manages this for you automatically.


---

## login

---
layout: page
title: Login
nav_order: 2
parent: Authentication
---

# Login

Allows the client to authenticate login credentials, initiate the 2FA process (if required) and create the security context (session) with the Meddbase server.

## JavaScript library method

```javascript
patientportal.auth.login({
    username: <username>,
    password: <password>,
    isOH: <is-oh>
});
```

## HTTP Method

| Verb | URL                                               |
|:-----|:--------------------------------------------------|
| POST | `/patientportalapi/auth/login` |

## URL Parameters

| Parameter | Type   | Description                                                 |
|:----------|:-------|:------------------------------------------------------------|
| is-oh | bool | True for the referral portal. False for the patient portal. |

## POST Parameters

| Parameter | Type   | Description                                                 |
|:----------|:-------|:------------------------------------------------------------|
| username | string | Patient’s email address. |
| password | string | Patient’s plain text password. |

## Returns

[AuthenticationData](../objects-and-data-types/authenticationdata)

## Remarks

If authentication is successful, a new session for the client is created and a new key ASP.NET_SessionId is added to the cookie. The client must ensure that this cookie will be sent in all further requests that needs to use the person’s security context.

If 2FA is required, the profile will be marked as awaiting 2FA and will not be logged in. Once marked as awaiting 2FA, [Submit2faCode](../authentication/submit2facode) must be completed successfully for the profile to be logged in.

The SessionID can expire, so the client must use the [ValidateLogin](../authentication/validatelogin) method to ensure that the security context is still created and the SessionID is still valid. If not, the client must login again.


---

## direct-login

---
layout: page
title: Direct Login
nav_order: 3
parent: Authentication
---

# Direct Login

Allows the client to authenticate their login using a unique token and to create the security context (session) with the Meddbase server.

## JavaScript library method

```javascript
patientportal.auth.directLogin({loginToken: <sslogin-token>});
```

## HTTP Method

| Verb | URL                                               |
|:-----|:--------------------------------------------------|
| POST | `/patientportalapi/auth/direct-login` |

## URL Parameters

| Parameter | Type   | Description                                                 |
|:----------|:-------|:------------------------------------------------------------|
| loginToken | guid | Unique login token. This token expires after 20 seconds of creation. |

## Returns

[AuthenticationData](../objects-and-data-types/authenticationdata)

## Remarks

This is used for [Single sign-on](../single-sign-on/single-sign-on).

If authentication is successful, a new session for the client is created and a new key ASP.NET_SessionId is added to the cookie. The client must ensure that this cookie will be sent in all further requests that needs to use the person’s security context.

The SessionID can expire, so the client must use the [ValidateLogin](../authentication/validatelogin) method to ensure that the security context is still created and the SessionID is still valid. If not, the client must login again.


---

## validatelogin

---
layout: page
title: ValidateLogin
nav_order: 4
parent: Authentication
---

# ValidateLogin

Confirms the validity of the current security context. Returns the current validation token and RemainingTime - the number of seconds for the session to stay active without any further request. Note that calling validateLogin does keep the session active.

## JavaScript library method

```javascript
patientportal.auth.validateLogin();
```

## HTTP Method

| Verb | URL                                               |
|:-----|:--------------------------------------------------|
| GET | `/patientportalapi/auth/validate` |

## Returned JSON

```json
{
    "Token": "380da8b1-d4ca-4d92-98d2-bbe3ce258a49",
    "RemainingTime": 569
}
```

## Remarks

If the actual security context is valid, HTTP status code is 2xx. Otherwise check the exception (see [Error handling](../error-handling/error-handling)) and use Login to create a new security context.

The client must provide the ASP.NET_SessionId key in the cookie.


---

## logout

---
layout: page
title: Logout
nav_order: 5
parent: Authentication
---

# Logout

Closes the security context.

## JavaScript library method

```javascript
patientportal.auth.logout();
```

## HTTP Method

| Verb | URL                                               |
|:-----|:--------------------------------------------------|
| GET | `/patientportalapi/auth/logout` |

## Remarks

If the user is not logged in the exception is thrown (see [Error handling](../error-handling/error-handling)).

The client must provide the ASP.NET_SessionId key in the cookie.


---

## submit2facode

---
layout: page
title: Submit2faCode
nav_order: 29
parent: Authentication
---

# Submit2faCode

Submits 2FA code and completes profile login.

## JavaScript library method

```javascript
patientportal.auth.submit2faCode({code: <code>});
```

## HTTP Method

| Verb | URL                                               |
|:-----|:--------------------------------------------------|
| POST | `/patientportalapi/auth/submit-2fa-code` |

## POST Parameters

| Parameter | Type   | Description                                                 |
|:----------|:-------|:------------------------------------------------------------|
| code | string | 2FA code. |

## Returns

[AuthenticationData](../objects-and-data-types/authenticationdata)
