# Academy entry from Nexus — 14 December 2026

When Academy is opened from Nexus, confirm the existing Nexus account with **Continue with my Nexus session**. The selected workspace is verified by the single-use launch ticket; no second password is needed. Direct Academy sign-in remains available. Choose **Use another KCS account** explicitly to enter different credentials.

The ticket stays only in the URL fragment until confirmation so the required application update can reload without losing it. It is never copied to local storage. Confirmation consumes it server-side, and the fragment is removed on departure. Existing credentials, roles and password verification are unchanged.

Validation:
- 24 isolated email/access-code sign-in and library access cases across 12 fixture accounts.
- 8 browser workspace cases, including a fresh launch into an already open login page, reload before confirmation and exact source identity.
- Hidden stale password-manager submissions use the issued Nexus launch rather than sending a second password; zero password re-submissions in these Nexus-entry tests.
- A short-lived, read-only technical Parent account also verified the actual production Nexus/Academy password transport and library access. It and its tokens were removed immediately.

The affected user's typed password was not available to the tests. Production credential rejection is not claimed to be independently reproduced or fixed by changing a password. The authenticated Nexus entry removes the unnecessary second password check.
