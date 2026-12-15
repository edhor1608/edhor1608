# How I use coding agents

Snapshot from two computers on 15 December 2026. Local dates use Europe/Berlin. I counted T3 Code v2 runs and delegations started from 3 October through 15 December at 21:00 CET.

## How often did the parent and child use different tools?

T3 Code recorded 1,978 delegation attempts across 1,185 parent runs. In 811 attempts (41.0%), the child used a different coding tool. Claude Code called Codex 451 times. Codex called Claude Code 114 times.

| Period | Runs | Completed | Days with starts | Delegation attempts | Different tool |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3–31 Oct | 3,507 | 3,276 | 29 | 868 | 420 |
| Nov | 2,406 | 2,274 | 24 | 826 | 252 |
| 1–15 Dec | 1,585 | 1,546 | 12 | 284 | 139 |
| Total | 7,498 | 7,096 | 65 | 1,978 | 811 |

The 7,498 runs belong to 2,079 threads. Of those, 323 were created by a user, 1,746 by an agent and 10 by the system. One run can be a question, a retry or a part of a larger task. A completed run says nothing about whether the change shipped.

| Tool on the run | 3–31 Oct | Nov | 1–15 Dec | Total |
| --- | ---: | ---: | ---: | ---: |
| Claude Code | 1,862 | 2,023 | 1,119 | 5,004 |
| Codex | 1,442 | 312 | 331 | 2,085 |
| Cursor | 148 | 19 | 19 | 186 |
| Antigravity | 0 | 0 | 112 | 112 |
| Muse | 37 | 52 | 4 | 93 |
| Pi | 17 | 0 | 0 | 17 |
| OpenCode | 1 | 0 | 0 | 1 |

I counted every attempt, including cancellations, interruptions and failures. T3 marked 1,893 attempts as completed, including 769 of the 811 that used a different tool.

I joined T3-managed subagent records (`app_owned`) to their parent runs using both run and thread IDs. I grouped account variants of Claude Code and Codex under their respective tools. A change of model within one tool does not count as a switch. I excluded 879 provider-native subagent records and 131 older T3 v1 turn IDs from this calculation. A delegation can also generate a run, so the columns overlap.

## Local history

I counted the records in the stores listed below on both machines, including archived Codex threads. Coverage starts at different times. I checked for repeated IDs across devices before counting. I never add T3 runs to the underlying tools. For example, 1,108 Codex thread IDs also appear in T3.

| Source | Count | What I counted |
| --- | ---: | --- |
| Codex | 4,019 | Thread IDs in four local databases, including 1,775 marked as subagents. 3,962 have positive token counters. |
| Claude Code | 1,048 | Union of 496 input history IDs and 556 session log IDs, excluding separate agent logs. |
| Cursor | 1,748 | Distinct IDs from local chat stores and nonempty transcripts, including subagents. The old profile counted ACP metadata files. |
| OpenCode | 366 | Session IDs with at least one message. |
| Pi | 120 | Session IDs from log headers, containing 16,795 message records. |

I found 4 additional Codex log IDs outside the selected database rows. I excluded those logs from both the thread and token counts.

Codex's thread counters summed to **77.26B tokens** at collection. They include automated work and can reflect reused context. The monthly table assigns each thread's entire counter to its start month. These numbers cannot tell me how much unique text I wrote, how much I paid or how productive I was.

## 2026 by month

| Month | Codex starts | Of which subagents | Codex tokens (M) | Claude Code first seen | Pi starts | GitHub contributions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-01 | 15 | 0 | 1.1 | 129 | 0 | 634 |
| 2026-02 | 145 | 75 | 1,736.7 | 41 | 0 | 602 |
| 2026-03 | 182 | 107 | 4,172.1 | 24 | 0 | 80 |
| 2026-04 | 481 | 435 | 7,521.4 | 36 | 32 | 167 |
| 2026-05 | 145 | 20 | 4,667.5 | 47 | 3 | 490 |
| 2026-06 | 297 | 25 | 3,580.1 | 11 | 0 | 180 |
| 2026-07 | 792 | 302 | 39,911.9 | 170 | 47 | 1,051 |
| 2026-08 | 466 | 331 | 5,791.5 | 15 | 35 | 318 |
| 2026-09 | 251 | 148 | 2,020.1 | 6 | 0 | 369 |
| 2026-10 | 768 | 223 | 5,049.4 | 75 | 3 | 1,006 |
| 2026-11 | 314 | 27 | 1,241.4 | 206 | 0 | 690 |
| 2026-12 | 146 | 82 | 1,539.2 | 288 | 0 | 285 |

December is partial. Claude Code dates use the earliest retained user or assistant entry or input history entry for each ID. Some Codex and OpenCode records predate 2026. The GitHub column uses GitHub's own calendar dates. It includes 5,872 contributions through the snapshot date, with 219 pull request contributions in the collection.

[Back to the profile](../README.md)
