# X66 - bugbounty.wiki class page, sqli: disclosed reports and how many carried a public bounty
fetched 2026-12-08 by the class-knowledge lane from https://bugbounty.wiki/class/sqli

[1] SQL injection: how it works, what to try, and real reports | bugbounty.wiki — bugbounty.wiki
https://bugbounty.wiki/class/sqli

SQL injection: how it works, what to try, and real reports | bugbounty.wiki

# SQL injection

Input reaches a database query as code, letting an attacker read or change data the application never meant to expose.

 disclosed reports 

1,660

 with a public bounty 

58

 median public bounty 

$1,750

 highest public bounty 

$25k

## How it works

Full lesson

The pattern behind every report in this class.

SQL injection is a class of vulnerability where user-supplied input reaches a database query without being properly separated from the query's logic. In the reports behind this lesson it appears across a very wide range of software: network management appliances, endpoint management products, monitoring tools, CMS platforms, login forms, API endpoints and even LLM libraries. The common thread is that some value the attacker controls, whether a URL parameter, a form field, a header, a cookie or a JSON key, is concatenated into a SQL string instead of being bound as a parameter. Programs care because a single injection point can expose or alter the entire database, and in many of these cases the database account ran with high privileges, turning the injection into file access or command execution.

What it usually leads to depends on the privileges of the database user and the surrounding application. In the evidence here it ranges from authentication bypass on login forms, through disclosure of credentials and other data, to remote code execution as SYSTEM or root on appliances where the service ran with excessive rights. Verbose database errors were a recurring helper, because they confirmed the injection and leaked query structure. The impact is therefore not just data theft: several reports show file writes, command execution and full administrative takeover.

It is most often found where an application builds queries dynamically from user input. That includes sort and order-by parameters, which cannot be bound as ordinary values and are frequently concatenated; filter and search fields; numeric identifiers taken from URL path segments; login and registration forms; password reset endpoints; JSON-RPC and SOAP handlers; and administrative action endpoints. The evidence also shows it in less obvious places such as HTTP headers, cookies, array keys, batch request dispatch and AI-generated queries, so a hunter should not limit testing to the obvious form fields.

The root cause is almost always the same: a developer takes a value from the request and places it directly into a SQL statement. The database then cannot tell where the intended data ends and where the query's own syntax begins. When an attacker supplies a quote or other syntax, the query is reinterpreted. The reports repeatedly describe this as concatenation without parameterisation, escaping or validation, and it appears in every kind of endpoint from servlet actions to REST paths.

## Things to try

All 1,262

Each line worked in a disclosed report. Test only what a program's scope allows.

### Other 334

- Review open source projects for queries built by concatenating user input, especially in newer versions.
- Check robots.txt for information disclosure and hidden paths.
- Send prompt injection to an LLM chain that generates Cypher or SQL queries and check whether arbitrary database operations can be produced.
- Send crafted request data to a Joomla site in the affected version range and look for SQL injection.

### Login and authentication endpoints 204

- Test login endpoints of enterprise appliance software for injection in the username field that alters the authentication query.
- Test smart licensing and token info endpoints, including account and username parameters, for SQL injection.
- Test the api_key and api_secret parameters in API endpoints for error-based SQL injection.
- Test the fb_user_id and tw_user_id parameters in signup.php for SQL injection and privilege escalation.

### Blind injection confirmation techniques 160

- Pass a scalar string instead of an array to an author exclusion parameter and confirm with a time delay.
- Enter a name containing a SQL injection payload in a quiz app, observe that the score page shows a large number of players with the same name, then use SQLMap with a second URL to extract admin credentials.
- Put a single quote in an APEX parameter and compare the error with two quotes, then inject database function calls to read version, hostname and internal address.
- After confirming UNION injection, list table names from the information schema and look for a users table with credentials.

### REST API list and filter parameters 117

- Test the metrics parameter in the /Forecasts/metrics REST API endpoint for in-band SQL injection.
- Test the keys of the where parameter to the ajax/api/hook/getHookList endpoint for SQL injection, requiring admin permissions.
- Send a GET to the alerts-by-revision endpoint with a time-delay condition and to the get-values endpoint with a crafted value parameter.
- Send crafted category, node and language parameters to the translations endpoint.

### Numeric identifier parameters 87

- Test a numeric-looking GET parameter on a details page with quote and boolean conditions to see whether it reaches the database unparameterised.
- Test the templateid parameter in content_css.php for SQL injection by supplying a value that alters the query result.
- Test the id parameter in suggest-link.php for SQL injection by supplying a value that manipulates the query.
- Test the ip and t parameters in php-stats.recjs.php for SQL injection.

## Bypasses and variations

- Authentication mechanisms in many of these products can be bypassed, allowing unauthenticated exploitation of SQL injection vulnerabilities.
- Inject a SQL condition into login fields to alter the authentication query and reach the admin area.
- Bypass authentication on appliance actions that require it, then exploit the injection.
- When request parameters are sanitised, try injecting SQL through HTTP headers such as Accept-Language, Via, Referer and User-Agent.
- When other parameters are sanitised, try injecting SQL through sort or order parameters used in ORDER BY clauses.
- Escaped input still reached a dynamic statement inside a stored procedure, so the escaping did not stop injection.

## Typical fixes

- Use parameterised queries or prepared statements for all database access and every user-supplied value, including sort, filter and identifier fields, instead of concatenating input into SQL.
- Run the web service and database user with least privilege rather than root or SYSTEM.
- Suppress raw database error messages and query text from responses, returning generic messages instead.
- Validate sort and order parameters against a fixed allowlist of allowed column names and directions.
- Fix the authentication bypass so injection points are not reachable without credentials.
- Validate and sanitise all user-supplied input, including HTTP headers and cookies, before using it in SQL queries.

## Tips for beginners

- Start with the features that build queries from user input: login and registration forms, password reset endpoints, search and filter fields, sort and order-by parameters, and numeric identifiers in URL paths. The evidence shows these are recurring injection points across many products, so they are a sensible first pass before moving to more obscure endpoints.
- Test sort and order-by parameters specifically. They are repeatedly injectable because column names cannot be bound as parameters, and developers often validate only that the value is non-empty rather than checking it against an allowlist. A sort direction or column name field is a good place to try a boolean condition or a time delay.
- Do not ignore HTTP headers and cookies. The evidence includes injection through Accept-Language, Via, Referer and User-Agent, and through cookie values. When request parameters appear sanitised, these are worth trying because they are often overlooked by both developers and scanners.
- Check whether authentication can be bypassed before you assume an injection point is out of reach. Several reports describe injection points that were described as authenticated but were reachable without credentials because the authentication check itself could be bypassed. If you find an admin-only endpoint, test the authentication boundary as well as the query.
- When you confirm injection, establish impact before reporting. A database error alone is weak. Show what the database user can do: read a table you should not see, bypass a login, or, where the account has high privileges, write a file or run a command. The evidence shows impact ranging from data disclosure to remote code execution, and the privilege level of the database account is central to that story.
- Use time-based confirmation carefully. Repeat the test with increasing delays to rule out network jitter, and compare against a normal baseline. The evidence includes cases where a five-second delay was compared with a zero-second delay, and where repeated tests with different sleep values were used to be sure.

## Start here: a reading path

Open the path

Clear reports in order, easiest first.

1. 1

Bypassing airport security via SQL injection

Likely the username was concatenated directly into the login SQL query instead of being passed as a parameter, so input could alter the query's logic.

Beginner
2. 2

I Asked PostgreSQL a Question It Wasn’t Supposed to Answer

The application concatenated the user-supplied category value directly into a SQL query instead of using parameterised queries.

Beginner
3. 3

Taking over 60k spyware user accounts with SQL injection

Likely the application built SQL queries by directly inserting user-supplied input (the imei parameter) without proper sanitisation or parameterised queries.

Beginner
4. 4

SQL-Injektion in Hafenverwaltung YABOOK erlaubt Umgehung der Authentisierung

Likely the application concatenated user input directly into the SQL login query instead of using parameterised queries, so crafted input altered the query logic.

Beginner
5. 5

Secure Code Audit 01: A Login and Avatar Upload in PHP

The code passes untrusted user input directly into SQL, file system paths, and include statements without validation, sanitisation, or encoding.

Beginner
6. 6

Hacking the NHS for Fun and No Profit

Likely the login form built SQL queries by directly inserting user input without parameterisation, and the application also stored weak MD5-hashed passwords and left backup files and directory indexes enabled.

Beginner
7. 7

[query-mysql] SQL Injection due to lack of user input sanitization allows to run arbitrary SQL queries when fetching data from database

The module constructs SQL queries by concatenating user-supplied values directly into the query string without escaping or parameterisation.

Beginner
8. 8

Dolibarr : unauthenticated contacts database theft

The public AJAX endpoint passed user-supplied email input directly into a SQL LIKE query without proper escaping or authentication, allowing wildcard injection.

Beginner

## Guides and techniques

The best explainers, cheat sheets and technique posts on SQL injection, from around the web.

- IC ![](https://bugbounty.wiki/logos/intigriti.com.webp) 

NoSQLi: A complete guide to exploiting advanced NoSQL injection vulnerabilities

Comprehensive guide to NoSQL injection covering operator injection, authentication bypass, time-based data extraction and server-side JavaScript execution.

 Explainer intigriti.com 
- YC ![](https://bugbounty.wiki/logos/yeswehack.com.webp) 

SQLi: The ultimate Bug Bounty guide to exploiting SQL injection vulnerabilities

Explains basic and advanced SQL injection including blind, time-based and out-of-band techniques with payload tailoring advice.

 Explainer yeswehack.com 12 Aug 2025 
- SD ![](https://bugbounty.wiki/logos/spaceraccoon.dev.webp) 

Same Same But Different: Discovering SQL Injections Incrementally with Isomorphic SQL Statements

Introduces isomorphic SQL statements to test injections across contexts while evading WAFs and sanitisation.

 Technique spaceraccoon.dev 5 Apr 2020 
- PN ![](https://bugbounty.wiki/logos/portswigger.net.webp) 

Cypher Injection Scanner

A Burp extension that scans for Cypher injection in Neo4j backed applications and GraphQL endpoints.

 portswigger.net 
- SC ![](https://bugbounty.wiki/logos/sensepost.com.webp) 

Getting rid of pre- and post-conditions in NoSQL injections

SensePost shows how to remove pre and post conditions in MongoDB syntax injection to make payloads more reliable.

 Technique sensepost.com 11 Mar 2025 

## Highest paid

The biggest public bounties for SQL injection.

## Newest reports

## Techniques

- Blind and time-based SQL injection 404

Reports disclosed per year Peak 2020: 264

2001 2026

Reports disclosed per year

| 2001 | 38 |
| --- | --- |
| 2007 | 2 |
| 2008 | 4 |
| 2010 | 11 |
| 2011 | 22 |
| 2012 | 6 |
| 2013 | 3 |
| 2014 | 9 |
| 2015 | 9 |
| 2016 | 22 |
| 2017 | 26 |
| 2018 | 31 |
| 2019 | 66 |
| 2020 | 264 |
| 2021 | 91 |
| 2022 | 140 |
| 2023 | 69 |
| 2024 | 172 |
| 2025 | 240 |
| 2026 | 231 |

## Where it turns up

- PHP 432
- WordPress 46
- .NET 43
- Node.js 40
- Java 37
- Python 37
- Apache HTTP Server 36
- Ruby on Rails 16
- Android 13
- AWS 9

## Programs that disclosed the most

- ZD ![](https://bugbounty.wiki/logos/zerodayinitiative.com.webp) Zero Day Initiative 499
- US ![](https://bugbounty.wiki/logos/defense.gov.webp) U.S. Dept Of Defense 68
- CT ![](https://bugbounty.wiki/logos/talosintelligence.com.webp) Cisco Talos 51
- MI ![](https://bugbounty.wiki/logos/microsoft.com.webp) Microsoft 43
- GS GitHub Security Lab 16
- ET ![](https://bugbounty.wiki/logos/eternal.com.webp) Eternal 14
- NA ![](https://bugbounty.wiki/logos/nasa.gov.webp) National Aeronautics and Space Administration (NASA) - Vulnerability Disclosure Program 9
- MO ![](https://bugbounty.wiki/logos/mozilla.org.webp) Mozilla 9
- UB ![](https://bugbounty.wiki/logos/uber.com.webp) Uber 8
- IB ![](https://bugbounty.wiki/logos/ibm.com.webp) IBM 8
