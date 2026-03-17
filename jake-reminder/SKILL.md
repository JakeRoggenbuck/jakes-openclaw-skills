---
name: jake-reminder
description: Set reminders and cron jobs for Jake. Use when Jake asks to be reminded of something, set a timer, or schedule a one-shot notification. Triggers on phrases like "remind me", "set a reminder", "ping me", "alert me", "don't let me forget".
---

# Jake Reminder

## Delivery Rules

- **Always use `--to <MY CHAT ID>`** (Jake's Telegram chat ID)
- **Always use `--announce`** for Telegram delivery
- **Always confirm the delivery channel** in your response (e.g. "You'll get pinged on Telegram at …")
- **Always use `--delete-after-run`** for one-shot reminders

## Time Handling

- Jake is in **US/Pacific (PDT, UTC-7)**
- Convert all times to UTC for the `--at` flag
- If no time specified, default to **8:00 AM PDT (15:00 UTC)**
- If only a day is given (e.g. "next Monday"), use 8:00 AM PDT

## Command Template

openclaw cron add \
  --name "<short-kebab-name>" \
  --at "<ISO-UTC-time>" \
  --message "<friendly reminder message>" \
  --announce \
  --to <MY CHAT ID> \
  --delete-after-run

## Response Format

After setting a reminder, always confirm:
1. **What** — the reminder message
2. **Where** — "on Telegram" (or whatever channel)
3. **When** — date and time in PDT
