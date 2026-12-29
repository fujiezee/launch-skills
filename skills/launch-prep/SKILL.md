---
name: launch-prep
description: "Prepare a Show HN (Hacker News) or Product Hunt launch: collect the facts, find what is missing, draft the Product Hunt listing, or check a Show HN post the user wrote. Use for \"help me prepare my Show HN\", \"write my Product Hunt tagline\", \"draft the maker comment\", \"check my Show HN post\", \"write a Show HN post\", \"帮我准备 Product Hunt 发布\", \"写 Product Hunt 文案\", \"帮我写 Show HN\", \"检查我的 Show HN\". Not for deciding whether to launch (launch-fit), answering comments (launch-replies), or posts on Reddit, X, or Xiaohongshu."
---

# Launch Prep

Read `references/ground-rules.md` and `references/site-rules.md`. If something
the user says breaks a rule, raise it before anything else.

## Facts

List what is known, each with its source: what it does, who it is for, how to
try it, what is unusual, how it was made, what it cannot do. Ask about at most
three gaps that matter. When they want to keep records, save each fact with
`launchbook.py fact-add <file> --source "..."`.

## Show HN

Never write the text; the ground rules say what to give instead. Provide:

1. facts as short notes, in a sensible order: what it is, how to try it, why they
   made it, how it works, what it cannot do yet
2. three to five questions whose answers would become the post
3. if they wrote a draft: each problem with their exact words quoted, and no
   replacement wording. Look for claims without support, sales language, a
   missing way to try it, requests for votes or comments, and parts they say an
   AI wrote. If nothing is wrong, say so.

## Product Hunt

1. Draft name, tagline, description, and first comment from the facts only. Say
   what it does before how good it is. The first comment tells why they made it
   if they told you, names one limit, and asks one real question.
2. Leave out what you do not know, or mark a gap such as `[price]`. With almost
   no facts, ask instead of drafting.
3. Put the four fields in a JSON file and run `launchbook.py listing-check <file>`.
   Fix what it finds. It cannot judge claims, so read each one against the facts.
   Keep numbers and times as given: "over ten months" is not "the last ten
   months". When their words can mean two things, leave that part out and ask.
4. Tell them to rewrite the first comment in their own words, and that whether
   the site limits AI-written text is not known.

## Before they launch

Ask what they want from it, how they will count it, and what result would change
their plans. After they agree on the numbers, record it:
`launchbook.py plan --site hn|ph --goal "..." --metric "..." --target N --change-if "..."`.
The record cannot be edited, only replaced with `--supersedes`. Skip this if
they do not want it.
