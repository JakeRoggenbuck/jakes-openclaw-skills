---
name: send-email
description: Send emails from 27 via Gmail SMTP. Use when asked to send an email, draft and send a message, or email someone. Triggers on phrases like "send an email", "email Jake", "shoot an email to", "send a message to [email]".
---

# Send Email

Credentials are in `.env` next to this file (loaded by the script automatically).

## Usage

Run the script with `python3`:

```bash
python3 ~/.openclaw/workspace/skills/send-email/scripts/send_email.py \
  --to "recipient@example.com" \
  --subject "Subject here" \
  --body "Body text here"
