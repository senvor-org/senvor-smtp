# Senvor with SMTP

Export SENVOR_API_KEY in the server environment. Use a fresh test key (sv_test_…) from your project. Never commit a real key.

Entry point is send.py.

Use Python 3. Set SENVOR_SMTP_HOST and SENVOR_SMTP_PORT to the STARTTLS submission endpoint for your deployment, then run `python3 send.py`.

Check Deliveries for the test message. No email should arrive in the recipient inbox. For HTTP samples, reuse an idempotency key only for identical retries.

Before production, authenticate callers, validate input, choose a verified sender, and derive the recipient from trusted account data.

https://www.usesenvor.com/docs/smtp/
