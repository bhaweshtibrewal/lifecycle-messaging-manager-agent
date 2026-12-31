# Stage cadences and existing-customer segments

For more cases than the six in `cadences.md`. Days there are the default. The names in `code` are only needed for a sending tool.

## One cadence per stage

| Stage | Who | Framing | Exit |
|---|---|---|---|
| Viewed | looked at the offer, took no step | what it is and who it suits | any reply, any next step |
| Started | began but did not finish | what is left and what to keep ready | reply, finish, "not interested" |
| Submitted | finished, waiting on you | what happens next and when | the status changes |
| Cancelled | stopped on purpose | one honest door back, no pressure | reply or "not interested" |
| Quoted but not paid | has a price, has not paid | what the price covers and how to pay | payment, reply, "not interested" |

Rules:

- People join on stage entry. Someone already mid-cadence carries on from their current step.
- A reply of any kind stops the cadence and a person answers.
- "Not interested" stops it at once. Hold them out for the quiet period you set (`not_interested_hold_days`).
- "Maybe later" with no action for `future_need_delay_days` gets exactly one email and its chat twin. Then nothing.
- Gaps widen: `gap_1`, `gap_2`, `gap_3`, each longer than the one before.

## Chat sizing

- Short enough that the full message shows before the "read more" fold on a phone. Test on a real screen.
- Quick-reply buttons map to reply classes: interested, not yet, not interested. The class is logged.
- No footer. The platform's own opt-out works on chat.
- Template category (marketing or utility) follows the platform's current rules. Check before submitting.

## Email shape

- The information first: what this is about and what is true.
- The one ask in the last lines, as one button.
- The legal footer: sender, real postal address, working unsubscribe. Written fresh for your product.

## Language variants

Write every email and chat message in English and in each local language your audience reads. A fluent reader checks
each variant. Keep the same facts, the same call to action and the same length limit.

## Existing-customer segment matrix

| Segment | Rule (your windows) | Series | Tone |
|---|---|---|---|
| New | first purchase within `new_window_days` | welcome, how to get value, one feedback ask late | helpful |
| One purchase, quiet | one purchase, older than `quiet_after_days` | what changed, one reason to return | warm |
| Several purchases | more than one purchase, older than `quiet_after_days` | what they used, what fits next | useful |
| Repeat | buys on a steady rhythm | news and updates, no pitch, one soft line at the end | partner |
| Follow-on event | an event that creates the next need, for example the customer opens a new location after a first order | the next product, framed by the event | timely |
| Event went the other way | the hoped-for outcome did not happen | support, what to try next, no pitch | kind |

Each segment gets a short series on day offsets (`series_offsets`) plus one periodic message (`periodic_interval_days`)
while the person stays in the segment. A person sits in one segment at a time: the latest event wins.

## Update template

One reusable template for periodic updates, with named placeholders such as `{headline}`, `{what_changed}` and
`{one_useful_link}`. Before approval, search every message for a brace or `[DATA_NEEDED]`. One left means the message
does not go out.
