# Six default cadences

The finished messages are in `cadences.csv`. **The days are rules of thumb of this crew, not results of a study.** Start with them, count
who answers after about 30 people per case, then move one day at a time.

| Case | `since` is the day | Steps, by day | Ends when | WhatsApp kind |
|---|---|---|---|---|
| stopped | they stopped halfway | 1 chat, 3 email, 8 chat | answer, done, stop | marketing |
| quote | you sent the quote | 2 email, 6 chat, 14 email | answer, paid, stop | marketing |
| payment | the payment failed | 0 email, 4 email, 10 email | paid, answer | service: about their contract, no offer in it |
| trial | 3 days before the end | 0 email, 3 chat, 10 email | plan chosen, answer, stop | marketing |
| once | they bought | 7 email, 30 email, 90 email | next purchase, answer, stop | marketing |
| cart | they left the basket | 1 email, 4 chat | bought, answer, stop | marketing |

**Three of these look like service and are not.** Meta's own list of marketing templates holds "You left {{items}} in your cart", "Your
loan application is {{pending_approval}}! Please log in to pick up where you left off" and "Your subscription will expire on {{date}}! Renew
today" ([template categories](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization), read
on 31 December 2026). So a cart, a half-finished form and a renewal need consent for marketing.

## Before you write anything: your payment service may do it

- Stripe repeats a failed card by itself: new accounts are set to
  [up to 8 tries in 2 weeks](https://docs.stripe.com/billing/revenue-recovery/smart-retries.md). So the last message stands on day 10, before the last try.
- Stripe can send the mail for a failed payment, for a card that expires and
  [7 days before a free trial ends](https://docs.stripe.com/billing/revenue-recovery/customer-emails.md). Turn that on and leave out the same step here. Two
  senders with one message look careless.
- Shopify has a ready automation for abandoned checkouts.
  [By default it writes only people who subscribed](https://help.shopify.com/en/manual/promoting-marketing/create-marketing/shopify-messaging/marketing-automations).

## Why the messages look like this

- The first one helps, the last one closes. "I will not write about it again" is only allowed if you keep to it.
- One question that can be answered with one word brings more to read than a button. It is also how you learn the reason.
- The last quote message asks for a month: a "not now" becomes a date.
- No pressure words, no countdown, no discount. A discount in step 2 teaches people to wait for step 2.
- What `{left}` means: the one open thing ("a photo of your garden"). Never a list. For "once" it is one useful tip.

Change the words to how the user speaks. Then run `scripts/drip_check.py references/cadences.csv` on the changed file.
