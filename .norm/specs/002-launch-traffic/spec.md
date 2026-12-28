# 002: Keep GitHub traffic around a launch

Status: confirmed, in progress

## Goal

GitHub keeps 14 days of traffic. Save it before and after a launch, and read it
without taking clones for users.

## In scope

- `launch-traffic`: the agent reads the numbers with `gh`; the script stores the
  answers and never connects to the network.
- Readings are merged by UTC day. Missing days are listed. A day counts as
  complete 12 hours after it ends, because GitHub shows new days late.
- The 7 days before are compared with the 7 days from launch day on, only when
  both are complete. Daily unique visitors are never added up.

## Out of scope

A scheduled job, getting stars, scoring a README, and other analytics. Separate
tools already keep traffic automatically; this is the part a launch needs.
