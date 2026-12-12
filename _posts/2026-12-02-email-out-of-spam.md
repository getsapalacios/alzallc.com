---
layout: post
title: "Your follow-up might be landing in spam: 3 settings to check"
seo_title: "Is Your Follow-Up Email Landing in Spam? 3 Settings to Check"
description: "Three settings on your email domain (SPF, DKIM and DMARC) help your follow-up email arrive. What changed in 2024 and the one question to ask this week."
category: Running your business
permalink: /blog/email-out-of-spam/
image:
  path: /assets/images/blog/email-out-of-spam.png
  alt: "Your follow-up might be landing in spam: 3 settings to check"
date: 2026-12-02 06:00:00 -0600
---

# Your follow-up might be landing in spam: 3 settings to check

*By Alza Services LLC*

You sent the quote and the reminder, and nobody wrote back. Maybe the customer changed their mind. Maybe they never saw your email.

I set up my own business newsletter this weekend. The writing was the easy part. Making sure the email actually arrives took the most work.

It made me think about every owner who follows up by email. If your follow-up lands in spam, it's the same as never sending it. The customer just thinks you didn't answer.

Here is the short version. Three settings on your email domain help receiving mail systems confirm that your email really comes from you. Without that proof, Google says mail might be marked as spam or rejected. Checking them takes one question and one short conversation, and this post tells you what to ask.

## What changed in 2024

Google's [sender guidelines](https://support.google.com/mail/answer/81126) say that starting February 1, 2024, all senders who email Gmail addresses need to set up SPF or DKIM for their sending domain. (Your sending domain is the part after the @ in your email address. SPF and DKIM are explained below.) Google also says messages that aren't authenticated this way "might be marked as spam or rejected."

Yahoo moved at the same time. Its [sender best practices](https://senders.yahooinc.com/best-practices) say enforcement of its sending standards began in February 2024, and ask every sender to use SPF or DKIM at a minimum.

There is one more setting, called DMARC. Google [recommends](https://support.google.com/mail/answer/81126) that you always set up all three for your domains. It requires all three only from bulk senders, meaning people who send more than 5,000 messages a day. Yahoo's rules for bulk senders also include DMARC. Most small businesses are nowhere near that volume. That doesn't make the three settings optional for you. Google still asks every sender for SPF or DKIM, and its recommendation covers all three.

## The 3 settings, in plain words

Each one is a short record kept with your domain's settings.

- **SPF** (Sender Policy Framework) is the list of who is allowed to send email as you.
- **DKIM** (DomainKeys Identified Mail) is a signature that shows a message wasn't changed on the way.
- **DMARC** (Domain-based Message Authentication, Reporting and Conformance) is your instruction for what to do with mail that fails the other two checks.

You don't have to start strict with DMARC. Google says it can start at a policy called "none," and Yahoo asks bulk senders for a policy of at least "none." Both accept it as a starting point.

## How to check yours this week

Start with one question for whoever runs your email or your website: "Are SPF, DKIM and DMARC set up for our domain?"

If they say yes, that's one thing checked. If they say no, or they aren't sure, ask them to set the three up.

Write the question down and send it today. It takes a minute, and you will know where you stand by the end of the week. A few more things to ask:

- Who made the change, and when?
- Is there one place where these settings are kept, so the next person can find them?
- If I add a new tool that sends email for me, who adds it to the list?

If you send newsletters, your newsletter service gives you the exact records to add. Here is the part I learned the hard way: copy the values exactly. One missing character and the check fails, and nothing tells you why.

It's a one-time setup, and mine took longer than I expected. After you make a change, give it some time to show up before you decide it didn't work.

If a free setting solves it, I'll tell you. You don't need to pay anyone for this part.

## Two rules for any business email list

If you send commercial email, meaning email that promotes your business, the Federal Trade Commission (FTC) has a [compliance guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business) for the federal law that covers it, called CAN-SPAM. Two points from it:

1. **Include a valid postal address.** A post office box you've registered with the U.S. Postal Service counts.
2. **Honor opt-outs.** You must honor a recipient's opt-out request within 10 business days. Yahoo also expects bulk senders to support [one-click unsubscribe](https://senders.yahooinc.com/best-practices).

This is general information, not legal advice.

## Where Alza fits

Alza sets up your follow-up and keeps it running, so your quotes and reminders go out on time. It's done for you, and kept running.

**[Book a free workflow review](https://cal.com/alza-unit-wz3opc/30min)**

