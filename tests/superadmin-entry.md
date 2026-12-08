# SuperAdmin entry

The explicit SuperAdmin login validates the current Nexus credentials and requests the server-verified superadmin workspace. Normal Academy accounts retain application-scoped passwords. The linked library destination survives login and is honored only for a verified SuperAdmin. Both the administration landing page and sidebar expose Manage library. Cross-origin submissions are rejected.

13 private browser checks pass for the actual Nexus link, real form/callback/session exchange, 390/820/1440 px, FR/EN, standalone login, unchanged Teacher login, rejected role escalation, incorrect credentials and cross-origin requests. A separate isolated server check confirms application password hashes and versions remain unchanged. No real account or message is changed.
