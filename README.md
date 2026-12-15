# Hi, I'm Jonas Rohde

Online I go by **edhor**. Read my last name backwards.

I'm a Software Engineer on the AI & Data team at [vivenu](https://vivenu.com). I work on the [AI Assistant](https://vivenu.com/vivenu-ai-assistant). Before that I worked on the apps people use at the gates of a venue and the integrations behind them.

I build tools for coding agents and write an internal Agentic Coding Digest. I also run small workshops at vivenu. Colleagues have picked up the review and verification workflows I shared, along with T3 Code and skills like pstack.

## How I work with coding agents

I used to build my own orchestration in [pi-tools](https://github.com/edhor1608/pi-tools/pull/21). These days I use Claude Code, Codex and Antigravity in T3 Code. I keep my review and verification workflows in [edhor-stack](https://github.com/edhor1608/edhor-stack).

When one agent delegates to another, how often does the tool change? In my T3 Code history, it happened in **811 of 1,978 delegation attempts (41%)**. Claude Code called Codex 451 times. Codex called Claude Code 114 times.

| 3 Oct to 15 Dec 2026 | Threads | Runs | Delegation attempts | Different tool |
| --- | ---: | ---: | ---: | ---: |
| Mac | 1,060 | 3,876 | 949 | 362 |
| Surface Book | 1,019 | 3,622 | 1,029 | 449 |
| **Total** | **2,079** | **7,498** | **1,978** | **811** |

<details>
<summary>My local agent history across both computers</summary>

As of 15 December 2026, my Codex databases held **4,019 threads** and **77.26B recorded tokens**, including subagents. The counters can include reused context. I also found 1,048 Claude Code session IDs, 1,748 Cursor conversation IDs, 366 OpenCode sessions and 120 Pi sessions. The tools retain different periods of history and can record the same work as T3 Code.

[Monthly breakdown and counting method](docs/agent-usage.md)

</details>

## What I build outside work

- **[Passepartout](https://github.com/edhor1608/passepartout)** · I'm building an iPhone app in Swift and a TypeScript CLI for my photos. [In one mutation run](https://github.com/edhor1608/passepartout/pull/81), eight tests caught no unique mutations. A broken crop still slipped through.
- **[MXL](https://mxl-legacy.de/)** · I joined a sim racing league as a driver, built its results site in 2017 and ended up running day-to-day operations. I'm now building [QWER Racing](https://qwer.racing/de) around the work that goes into a race after everyone crosses the line.

If you read one thing, I'd pick [the Android investigation](https://edhor.me/blog/the-most-valuable-thing-an-agent-did-was-not-code/). A database lookup got ten times faster. So why was the app still freezing for seconds?

[More projects and writing](https://edhor.me/) · [LinkedIn](https://www.linkedin.com/in/jonas-rohde/)
