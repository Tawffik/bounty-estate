fetched 2026-12-10 from https://hackerone.com/reports/2967032

HackerOne #2967032, U.S. Dept of Defense - IDOR exposing PII of tens of thousands. Captured as text from the report page (the page is client-rendered; this is the
rendered summary and timeline). This capture supports the `IDOR-ADMIN` class file: bulk PII read through a swapped identifier.

[1] U.S. Dept Of Defense | Report #2967032 - IDOR Exposes PII of Tens of Thousands of Users and Supervisors | HackerOne — hackerone.com (2025-01-30)
https://hackerone.com/reports/2967032

U.S. Dept Of Defense | Report #2967032 - IDOR Exposes PII of Tens of Thousands of Users and Supervisors | HackerOne

IDOR Exposes PII of Tens of Thousands of Users and Supervisors

Timeline 

 submitted a report to U.S. Dept Of Defense.

January 30, 2025, 4:28pm UTC

Description: While using the system as intended (submitting a SAAR), I noticed there is an insure direct object Reference vulnerability in the application. Users can modify the URL parameter `saarnId` to view and possibly edit other user's SAARs. CAC Required

## References

https://cwe.mitre.org/data/definitions/639.html https://cwe.mitre.org/data/definitions/284.html

## Impact

This vulnerability leaks the following information on tens of thousands of users:

- Address
- Full Name
- Email
- Phone Number
- DoB
- Supervisor
- DODID Number
- Controlled Unclassified Information
- Clearance Level
- User ID

## System Host(s)

███████

## Affected Product(s) and Version(s)

N/A

## Steps to Reproduce

1. Navigate to the following endpoint: █████
2. Change the parameter value: saarnid to a lower number. 
3. View the information associated with the SAAR another user's SAAR.

## Suggested Mitigation/Remediation Actions

You can prevent Insecure Direct Object References (IDOR) by using secure identifiers (e.g., UUIDs) and verifying permissions.

 Bot:

posted a comment. 

January 30, 2025, 4:28pm UTC

Greetings from the Department of Defense (DoD),

Thank you for supporting the DoD Vulnerability Disclosure Program (VDP).

By submitting this report, you acknowledge understanding of, and agreement to, the DoD Vulnerability Disclosure Policy as detailed at @DeptofDefense.

The VDP Team will review your report to ensure compliance with the DoD Vulnerability Disclosure Policy. If your report is determined to be out-of-scope, it will be closed without action.

We will attempt to validate in-scope vulnerability reports and may request additional information from you if necessary. We will forward reports with validated vulnerabilities to DoD system owners for their action.

Our goal is to provide you with status updates not less than every two weeks until the reported vulnerability is resolved.

Regards,

The VDP Team

terminalnode

U.S. Dept Of Defense staff

updated the severity to medium. 

January 30, 2025, 6:23pm UTC

terminalnode

U.S. Dept Of Defense staff

changed the status to Triaged. 

January 30, 2025, 6:24pm UTC

We have validated the vulnerability you reported and are preparing to forward this report to the affected DoD system owner for resolution.

Thank you for bringing this vulnerability to our attention!

We will endeavor to answer any questions the system owners may have regarding this report; however, there is a possibility we will need to contact you if they require more information to resolve the vulnerability.

You will receive another status update after we have confirmed your report has been resolved by the system owner. If you have any questions, please let me know.

Thanks again for supporting the DoD Vulnerability Disclosure Program.

tacnull

January 30, 2025, 7:56pm UTC

Great! Sounds good. Glad to help if they have any questions. Curious though, is the CVSS score/severity automatically set? If verified, I'd suggest a higher score. Respectfully,

terminalnode

U.S. Dept Of Defense staff

January 30, 2025, 8:52pm UTC

@turbul3nce 

Thanks for your concerns and reply. The score is not something that is automatically set, but based on the severity and that some of that information is not considered PII since it falls under the rolodex exception (these elements encompass the full name, DoD ID, DoD benefits number, pay grade or rank, office phone number, office address, and office email address). I do see, however, the EDIPI/user id is visible for some of these and have adjusted it accordingly.

U.S. Dept Of Defense staff

updated the severity from medium to high. 

January 30, 2025, 8:52pm UTC

tacnull

January 31, 2025, 2:07am UTC

Thank you for your prompt response. And correct. I didn't mention in the report, but yes. Once you navigate to another object, if you click through the tabs up top (user, supervisor, review, etc), a lot more information can be obtained. As you said, EDIPNIDs, userIDs, emails, addresses, numbers, signed documents pertaining to each request, which may contain socials (depending on the type of request), etc for around 37k users.

ashuracipher

closed the report and changed the status to Resolved. 

February 10, 2025, 12:41pm UTC

The vulnerability you reported has been resolved and this report is now closed. If you have any further questions or disagree that the report is resolved, please let us know.

Thank you for your time and effort to improve the security of the DoD information network.

tacnull

February 13, 2025, 10:01pm UTC

tacnull

August 19, 2025, 2:53am UTC

ag3nt-j1

January 12, 2026, 7:42pm UTC

Thanks for participating in the DoD Vulnerability Disclosure Program. We're publicly disclosing your resolved report at this time. We also lock the report on the disclosure but feel free to reach out to us at dc3.vdpquestions@us.af.mil if there are any questions, concerns or issues.

January 12, 2026, 7:42pm UTC

U.S. Dept Of Defense

January 12, 2026, 7:42pm UTC

January 30, 2025, 4:28pm UTC

January 12, 2026, 7:42pm UTC

Bounty
