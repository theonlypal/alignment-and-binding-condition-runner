# Security

Never commit credentials. The runner accepts `OPENAI_API_KEY` or `OPENAI_API_KEY_FILE`, redacts authorization headers before persistence, and scans evidence for recognizable secret patterns during verification.

