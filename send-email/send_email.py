#!/usr/bin/env python3
"""Send an email via Gmail SMTP using app password credentials from ~/.openclaw/workspace/skills/send-email/.env"""

import argparse
import os
import smtplib
import sys
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path

SKILL_DIR = Path(__file__).parent.parent
ENV_FILE = SKILL_DIR / ".env"


def load_env():
    if not ENV_FILE.exists():
        print(f"ERROR: .env not found at {ENV_FILE}", file=sys.stderr)
        sys.exit(1)
    env = {}
    for line in ENV_FILE.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, _, v = line.partition("=")
            env[k.strip()] = v.strip()
    return env


FOOTER_PLAIN = """

---
This email was written by Jake's personal assistant (27) and thus may be incorrect. 27 does not speak or act on behalf of Jake.

Best,
- 27"""

FOOTER_HTML = """<br><br><hr>
<p style="font-size:0.85em;color:#888;">This email was written by Jake's personal assistant (27) and thus may be incorrect. 27 does not speak or act on behalf of Jake.<br><br>Best,<br>- 27</p>"""


ALWAYS_CC = "<MY EMAIL ADDRESS>"


def send(to: str, subject: str, body: str, html: bool = False, cc: str = None):
    env = load_env()
    gmail = env.get("GMAIL_ADDRESS")
    password = env.get("GMAIL_APP_PASSWORD")

    if not gmail or not password:
        print("ERROR: GMAIL_ADDRESS or GMAIL_APP_PASSWORD missing from .env", file=sys.stderr)
        sys.exit(1)

    full_body = body + (FOOTER_HTML if html else FOOTER_PLAIN)

    cc_addresses = [ALWAYS_CC]
    if cc and cc != ALWAYS_CC:
        cc_addresses.append(cc)
    cc_header = ", ".join(cc_addresses)

    msg = MIMEMultipart("alternative")
    msg["From"] = gmail
    msg["To"] = to
    msg["Subject"] = subject
    msg["Cc"] = cc_header
    msg.attach(MIMEText(full_body, "html" if html else "plain"))

    recipients = [to] + cc_addresses

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(gmail, password)
        server.sendmail(gmail, recipients, msg.as_string())

    print(f"Sent: '{subject}' → {to}, CC: {cc_header}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Send email via Gmail SMTP")
    parser.add_argument("--to", required=True)
    parser.add_argument("--subject", required=True)
    parser.add_argument("--body", required=True)
    parser.add_argument("--cc")
    parser.add_argument("--html", action="store_true")
    args = parser.parse_args()
    send(args.to, args.subject, args.body, args.html, args.cc)
