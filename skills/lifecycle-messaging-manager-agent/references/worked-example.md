# Worked example 1: ten people in a spreadsheet

Invented: Sofia plans and looks after gardens, alone. She keeps quotes, bookings and customers in one sheet and "always means to follow
up". The file is `examples/people.csv`, so you can repeat the run.

```text
$ python3 today.py people.csv --date 2027-01-14 --save send.csv
SEND TODAY: 4
  q2  quote: step 1 by email
  q4  quote: step 3 by email
  p1  payment: step 1 by email
  c1  stopped: step 1 by chat
NEEDS A LOOK: 2
  c2  stopped: 'please not' in stop is neither yes nor no: nothing is written
  o1  once: 97 days late for a first message: write one line yourself or let it be
NO CONSENT: 1
  c3  stopped: no consent for email
LATER: 2
  q1  quote: step 2 on 2027-01-15
  p1  once: has another message today
DO NOT WRITE: 1
  q3  quote: answered: write back yourself
4 finished messages in send.csv. After sending, write the step and the day into last_step and last_sent.
10 rows judged for 2027-01-14. Read your inbox first: a reply that is not in the list cannot be seen here.
```

**The finished message for q4, from send.csv:**

```text
Subject: Shall I close the quote?

Hi Theo,

I have not heard from you about the front hedge, so I will close the quote on 20 January. If the timing was wrong, answer with
a month and I will write to you then. If you chose someone else, that is fine too. One line about the reason would help me.
```

**What the agent says.** "Four messages, five minutes. Mara answered, so she gets you and not a text. Lea wrote 'please not': I count that as
a stop, please write 'yes' into that column. Ines has a failed payment, so the tip about spring waits. Karl bought 97 days ago and never
heard from you: one personal line, not message 1 of 3."

**What it cannot know:** whether someone answered by phone. Sofia looks at her inbox first, sends by hand and writes step and day into the sheet.

# Worked example 2: a cadence inside a product (invented)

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
