# Status map template

Save as `status-map.csv`.

```csv
status,message,channel,action,layer
started,none,,,
documents_pending,help to finish,chat,upload the missing document,marketing
payment_pending,reminder with the amount and link,email,complete payment,transactional
under_review,what happens next,email,none (information only),transactional
needs_correction,what to fix and how,chat,fix the named field,transactional
completed,thank you and next step,email,download the confirmation,transactional
abandoned_30_days,a final open door,email,restart in one click,marketing
```

## Rules

- One row per status. `message` is `none` when silence is better.
- `action` is the single thing the message asks for.
- `layer` separates required notices from optional re-engagement.
