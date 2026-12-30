# Worked example (invented)

An invented company sells online bookkeeping courses to small shop owners. Every number below is invented and every
day value was set by the owner.

**Status map.** Six statuses. Two get no marketing message because a transactional notice already covers them.

**Stage cadence: started, two lessons left.** Gaps set by the owner: day 1, day 3, day 8.

| Step | Day | Channel | Message (English) | Call to action |
|---|---|---|---|---|
| 1 | 1 | chat | You are two lessons from your first ledger. Pick up where you left off. | Quick replies: Continue, Not yet, Not interested |
| 2 | 3 | email | Subject: Two lessons left. Body: what the next lesson covers and how long it takes. | Continue the course |
| 3 | 8 | chat | Still keen? Your progress is saved. | Quick replies: Continue, Not yet, Not interested |

Each row also has a local-language variant, checked by a fluent reader. A reply at any step stops the cadence.
"Not yet" with no action for 30 days gets one email and its chat twin.

**Segment series: one purchase, quiet.** Quiet after 60 days. Offsets day 0 and day 10, then one message every 90 days
while in the segment. 412 invented customers fall in it this month.

**Update template.** `{headline}`, `{what_changed}` and `{one_useful_link}`. The first draft still had
`{one_useful_link}` in the chat version, so it was held until filled.

**Check.** `drip_check.py` passed after one fix: step 3 had two links, now one.

**Hand-off.** Cadence and segment sheets to the Demand Generation Manager Agent for entry rules and testing. Two chat
templates flagged as marketing category. The legal footer is waiting on the owner's yes.
