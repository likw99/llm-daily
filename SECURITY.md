# Security

Keep local credentials in an ignored .env file. In Actions, use repository
secrets and grant only the permissions needed for enabled services. Use
separate credentials and provider spending limits for each deployment.
Keep subscriber records outside the repository.

Before committing, run `gitleaks git --redact --staged`. Review generated
content before sharing it. The daily workflow checks archive and output
files before committing or uploading them. External publishers run earlier,
so use archive-only mode when testing with live sources.

If a credential leaks, revoke it immediately, inspect provider activity,
and replace it. Removing a commit alone cannot revoke access.

[Report a vulnerability privately](https://github.com/likw99/llm-daily/security/advisories/new)
through GitHub or contact the maintainer privately.
Include the affected version and redacted reproduction steps. Never post
credentials, subscriber data, or unredacted logs in an issue or PR.
