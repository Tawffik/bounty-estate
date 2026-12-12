fetched 2026-12-07 15:49  by the lifecycle lane from https://github.com/onyx-dot-app/onyx/security/advisories/GHSA-vg3h-35f7-7w6r
Redacted 2026-12-07: the `?jwt=` query strings GitHub puts on advisory images are short-lived asset-signing tokens, not evidence; the links are otherwise as fetched.

IDOR in /chat/file/{file_id} allows any authenticated user to download other users files · Advisory · onyx-dot-app/onyx · GitHub — github.com (2026-04-29)
https://github.com/onyx-dot-app/onyx/security/advisories/GHSA-vg3h-35f7-7w6r

IDOR in /chat/file/{file_id} allows any authenticated user to download other users files · Advisory · onyx-dot-app/onyx · GitHub

# IDOR in /chat/file/{file_id} allows any authenticated user to download other users files 

 Moderate 

jmelahman published GHSA-vg3h-35f7-7w6r

Apr 29, 2026

## Package

 onyx (pip) 

## Affected versions

< 3.0.9, >= 3.1.0 < 3.1.6, >= 3.2.0 < 3.2.6

## Patched versions

3.0.9, 3.1.6, 3.2.6

## Description

### Summary

The `GET /chat/file/{file_id}` endpoint allows any authenticated user to download any other user's uploaded files by providing the file UUID. The endpoint verifies the caller is authenticated but never checks that the file belongs to them. An attacker who knows or obtains a file UUID can access confidential documents, chat attachments, and other files uploaded by any user in the system.

### Details

The vulnerable endpoint is in `backend/onyx/server/query_and_chat/chat_backend.py`, lines 795-828.

```
@router.get("/file/{file_id:path}", tags=PUBLIC_API_TAGS)
def fetch_chat_file(
    file_id: str,
    request: Request,
    _: User = Depends(current_user),
    db_session: Session = Depends(get_session),
) -> Response:
    file_id_from_user_file = get_file_id_by_user_file_id(file_id, db_session)
    if file_id_from_user_file:
        file_id = file_id_from_user_file
    file_store = get_default_file_store()
    file_record = file_store.read_file_record(file_id)
    # ... serves the file
```

The user object is assigned to `_` (discarded). The file is fetched purely by `file_id` with no ownership check. The helper function `get_file_id_by_user_file_id()` in `backend/onyx/db/user_file.py` (line 112) also performs no user filtering.

Both the `file_id` (storage UUID) and the `user_file_id` (user-facing UUID) work as lookup keys, and neither path verifies ownership.

Step 1: Register two users (4b0dx = victim/admin, hacker = attacker/normal user) and login on each account in different browsers

4b0dx account: ![image](https://private-user-images.githubusercontent.com/80603216/570610917-c694ee48-8e6b-4c4e-bf24-70bf0bbd9c29.png?jwt=<redacted-on-capture>)

Hacker account: ![image](https://private-user-images.githubusercontent.com/80603216/570614603-fa94c041-27f2-4a60-a9ed-bf884425aabf.png?jwt=<redacted-on-capture>)

Step 2: Admin uploads a confidential file to their chat session

![image](https://private-user-images.githubusercontent.com/80603216/570615520-b864f042-d6fe-4343-8b1e-b7ecc1677cab.png?jwt=<redacted-on-capture>)

Step 3: Hacker downloads the admin's file (IDOR)

The hacker uses the admin's file UUID with their own session cookie:

![image](https://private-user-images.githubusercontent.com/80603216/570618408-36fd6147-7c54-4ab6-a4c7-858300dbe63e.png?jwt=<redacted-on-capture>)

The hacker received the admin's confidential file. The same file content is returned regardless of which user makes the request.

### Impact

Any authenticated user can download any other user's files by providing a file UUID.

### Severity

 Moderate 

 6.5 

 This score calculates overall vulnerability severity from 0 to 10 and is based on the Common Vulnerability Scoring System (CVSS). 

#### CVSS v3 base metrics

 Attack vector 

Network

 Attack complexity 

Low

 Privileges required 

 User interaction 

 Scope 

Unchanged

 Confidentiality 

High

 Integrity 

 Attack vector: More severe the more the remote (logically and physically) an attacker can be in order to exploit the vulnerability. 

 Attack complexity: More severe for the least complex attacks. 

 Privileges required: More severe if no privileges are required. 

 User interaction: More severe when no user interaction is required. 

 Scope: More severe when a scope change occurs, e.g. one vulnerable component impacts resources in components beyond its security scope. 

 Confidentiality: More severe when loss of data confidentiality is highest, measuring the level of data access available to an unauthorized user. 

 Integrity: More severe when loss of data integrity is the highest, measuring the consequence of data modification possible by an unauthorized user. 

 Availability: More severe when the loss of impacted component availability is highest. 

CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N

### Weaknesses

 Weakness CWE-639 

#### Authorization Bypass Through User-Controlled Key

 The system's authorization functionality does not prevent one user from gaining access to another user's data or record by modifying the key value identifying the data. Learn more on MITRE.

### Credits

- ![@AbdrrahimDahmani](https://avatars.githubusercontent.com/u/80603216?s=40&v=4) AbdrrahimDahmani Reporter