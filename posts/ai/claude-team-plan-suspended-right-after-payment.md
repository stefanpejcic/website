---
title: "Claude Team plan suspended one minute after paying for a year, and no refund"
description: "I paid $480 for an annual Claude Team plan for OpenPanel, and the organization was suspended before the payment even cleared. No reason, no human, no refund."
date: "2026-12-10T10:30:00+01:00"
categories: ["ai"]
tags: ["Security"]
image: "/blog/media/2026/12/claude-organization-on-hold-review-requested.png"
---

On December 8, 2026 I bought an annual Claude Team plan for OpenPanel with the company card.
Anthropic's automated systems suspended the organization for "suspicious patterns" at the same
minute the $480 payment went through, the appeal was rejected three hours later without a reason,
and the refund was refused because of that same suspension. I never got to use what I paid for.

This is not a sysadmin how-to like the rest of the blog. It is a timeline, with screenshots of every
step, of what happens when an automated fraud check gets it wrong and there is no human behind it.

## What I bought

| Item | Details |
|---|---|
| Plan | Claude Team plan, Standard seats |
| Seats | 2 (me and one team member) |
| Billing | Annual, December 8, 2026 to December 8, 2027 |
| Price | $480.00 ($240 per seat) |
| Paid with | Company Mercury virtual credit card |

The plan was meant to be a test: two seats first, and if it worked for us, the rest of the team.
I picked annual billing right away because it is cheaper per month.

## Two failed charges, then a successful one

The only thing in the whole process that could look unusual is how the payment went. The daily
spending limit on the card was lower than $480, something I had completely forgotten. The first two
charge attempts were declined by the bank, I raised the limit in the Mercury app, and the third
attempt went through.

![Mercury app transactions for the virtual card: two failed $480 Anthropic charges and one successful $480 charge on the same day](/blog/media/2026/12/claude-mercury-two-failed-one-paid.jpg)

Anthropic's billing (Stripe) sent the usual "payment was unsuccessful again" email at 12:41:

![Email from Anthropic at 12:41: $480.00 payment to Anthropic, PBC was unsuccessful again](/blog/media/2026/12/claude-payment-unsuccessful-again.png)

A card declined for a daily limit and then paid after the limit is raised is about the most normal
thing that happens to a company card. That is still my only guess at what triggered the check,
because nobody ever told me.

## 12:42: suspended before the receipt arrived

One minute later, at 12:42, two emails arrived. The order in the inbox matters: the suspension
came first, and the receipt for the successful payment came after it.

![Webmail inbox: 12:41 payment unsuccessful, 12:42 Your account has been suspended, then 12:42 Your receipt from Anthropic, PBC](/blog/media/2026/12/claude-account-suspended-email.png)

> Our automated systems detected suspicious patterns with your account, which violate our Usage
> Policy. As a result, we have revoked your access to Claude.

The receipt confirms the full year was charged and paid:

![Anthropic receipt #2953-3570-4983: Team plan Standard, quantity 2 at $240 each, $480 paid on December 8, 2026, period December 8, 2026 to December 8, 2027](/blog/media/2026/12/claude-receipt-480-team-annual.png)

So the organization was flagged while the payment was still being retried, and Anthropic took the
money for a year anyway. The organization existed for about a minute before it was locked: there
was no usage that could have violated any policy.

## The appeal: "review requested"

Opening claude.ai sends you to `claude.ai/restricted`. My own account was "in good standing",
only the OpenPanel organization was "paused because of unusual activity". I requested a review
there, exactly as the suspension email and the help pages say to do.

![claude.ai/restricted page: An organization you belong to is on hold, OpenPanel Team, Review requested, with a TS- reference number](/blog/media/2026/12/claude-organization-on-hold-review-requested.png)

The confirmation came at 12:47:

![Email from Anthropic's Safeguards Team at 12:47: We received your request to review the suspension of your organization](/blog/media/2026/12/claude-review-request-received.png)

## Emailing support: answered by a bot

At 13:42 I wrote to `support@anthropic.com` with the subject "Urgent: Account Suspended
Immediately After Successful Annual Subscription Payment", the review reference and screenshots
of the whole sequence. The answer came two minutes later, from the "Fin AI Agent":

![Reply from Fin AI Agent at 13:44: support cannot confirm the reasons for a suspension or lift a ban, all inquiries must go through the appeals form](/blog/media/2026/12/claude-fin-ai-agent-email-reply.png)

> members of the Anthropic Support team are unable to confirm the reasons why a suspension has
> taken place, nor do they have the ability to lift a ban. [...] Further messages to the support
> inbox regarding this issue may not be responded to.

In other words: support cannot tell you why, cannot fix it, and may not answer you again.

## Asking for a refund: also a bot

If the account cannot be used, the obvious next step is a refund. The only refund channel is the
same Fin chatbot in the Claude help center. I picked "Claude Refund Request":

![Fin AI Agent chat in the Claude help center: the user accepts the chatbot terms and selects Claude Refund Request](/blog/media/2026/12/claude-fin-refund-request.png)

It found the OpenPanel Team plan, I confirmed it, and the answer was:

![Fin AI Agent: unable to issue a refund for previous subscription charges due to a violation of our Consumer Terms of Service, your subscription has been cancelled](/blog/media/2026/12/claude-fin-refund-denied.png)

> After reviewing your account, we are unable to issue a refund for your previous subscription
> charges due to a violation of our Consumer Terms of Service. Your subscription has been cancelled.

Two things about that answer. It cites the *Consumer* Terms for a Team plan bought by a company.
And it does not say which term was violated, because nobody can: the "violation" is the automated
flag from 12:42 and nothing else.

The billing page now shows a cancelled plan, no seats, and the $480 invoice as paid:

![Claude organization billing page: Team plan (Canceled), organization has lost access to the Team plan, invoice from December 8, 2026 for 2 seats, $480.00, Paid](/blog/media/2026/12/claude-billing-team-plan-canceled-paid.png)

![Stripe invoice page for Anthropic, PBC: invoice XA2BL5AB-0001 paid, $480.00, December 8, 2026](/blog/media/2026/12/claude-stripe-invoice-paid.png)

## 15:43: "final decision"

Three hours after the review request:

![claude.ai page: We've made a final decision. After careful review, we decided not to restore access to Claude for OpenPanel. This decision is final.](/blog/media/2026/12/claude-final-decision.png)

> This decision is final, so you can't request another review. Support can't review appeals or
> share more about this decision.

No reason, no second review, and no way to reach a person. The money stays with Anthropic, the
access does not come back.

## Going through the bank and Stripe

With every Anthropic channel closed, I went to the payment side:

1. **Mercury support**: I asked to cancel the charge. They could not, because the transaction was
   still pending, and told me to wait.
2. **Mercury dispute**: I opened a transaction dispute for the $480 in the Mercury app at 16:19.

   ![Mercury app: You've submitted a transaction dispute for Anthropic, -$480.00, card ending 4730](/blog/media/2026/12/claude-mercury-dispute-submitted.jpg)

3. **Reply to Anthropic support** at 16:29, with the full screenshot gallery, asking that an actual
   person look at the case instead of another automated reply.

   ![Sent email to Anthropic support at 16:29 asking for a human to review the case, with a link to the screenshot gallery](/blog/media/2026/12/claude-reply-to-support.png)

4. **Stripe complaint form**: Stripe processes Anthropic's payments, so I filed a complaint there too.

   ![Stripe Complaints page: Thank you, thanks for your submission, we'll be in touch soon](/blog/media/2026/12/claude-stripe-complaint-submitted.png)

## What I would do differently

- **Monthly first.** I regret going annual on day one. A month would have cost $60 and I would not
  care much. A year is $480 for nothing.
- **Raise the card limit before checkout.** If declined attempts are what tripped the check, a
  single clean payment might have avoided all of this. It should not matter, but it apparently does.
- **Screenshot everything as it happens.** Every step above has a timestamp. Without that, a
  dispute is your word against an automated system.
- **Know that there is no human escalation.** Safeguards decisions are final, support cannot see
  or change them, and the refund bot denies refunds because of the suspension it cannot explain.

## Current status

As of December 10, 2026: the OpenPanel organization is suspended with a "final" decision, the
$480 annual payment is with Anthropic, the refund was denied by the chatbot, the Mercury dispute
and the Stripe complaint are open, and no person at Anthropic has answered. I will update this post
when the dispute is decided or someone from Anthropic responds.
