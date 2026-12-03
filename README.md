<div align="center">

# Maciej Szulia

**Information systems engenieer**

Agentic engineering: requirements, agent orchestration, acceptance on tests.<br>
Production web systems & APIs. Developer tools and controlled languages for AI agents.<br>
Small-scale farmer & agritourism host.

English | [Polski](README.pl.md)

**2** systems in production | **2,268** commits in them since July 2026 | **55** public repositories<br>
<sub>Measured on 2026-12-01.</sub>

</div>

## How I work

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/how-i-work-dark.svg">
    <img src="assets/how-i-work-light.svg" alt="Diagram. Top row, left to right: requirements, lead session, second session, tests, production. Under the first four stages stand four public tools: PK and CE, claude-code-skills, tractatus-skills, pullrequest-sandbox." width="830">
  </picture>
</p>

Two agent sessions work as a pair: one plans and reviews, the other measures and writes code.

Two Hermes agents on a local Qwen model in tmux: agroharness plans and checks, agroworker does one task at a time.

<p align="center"><img src="assets/local-agents-tmux.png" alt="Terminal with two Hermes Agent panes: agroharness on top, agroworker below, both on a local Qwen model." width="620"></p>

## In production

- **[agrocamping.eu](https://www.agrocamping.eu/)**: a booking website in 3 languages with its own API and payments. A working accommodation business takes its bookings here. [How it works](case-studies/agrocamping-website.md)
- **Reception panel**: the system the front desk works in: bookings, mail, WhatsApp, financial records. [How it works](case-studies/agrocamping-reception.md)

The code of these 2 systems is private. I show it live, to a person.

## Public work

| Area | Repository | What it does |
|---|---|---|
| Controlled languages | [polszczyzna-kontrolowana](https://github.com/maciejszulia/polszczyzna-kontrolowana) | 32 rules that leave each Polish sentence one meaning, with a linter and a Claude skill. |
| | [controlled-english](https://github.com/maciejszulia/controlled-english) | Controlled English (CE): rules that leave each English sentence one meaning, for specs, pull requests and agent briefs; a Claude skill. |
| | [pk-rewriter](https://github.com/maciejszulia/pk-rewriter) | Local Qwen models rewrite Polish instructions into Controlled Polish; a linter checks each result. |
| AI agents | [claude-code-skills](https://github.com/maciejszulia/claude-code-skills) | Nine skills and the hooks that keep my AI agents in check. |
| | [tractatus-skills](https://github.com/maciejszulia/tractatus-skills) | Skills that list what has to be true before an agent starts and before it reports "done". |
| | [rag-agrocamping](https://github.com/maciejszulia/rag-agrocamping) | Local document search (RAG) over Markdown files with TF-IDF vectors; runs fully offline. |
| Developer tools | [pullrequest-sandbox](https://github.com/maciejszulia/pullrequest-sandbox) | Runs untrusted repository code and tests open pull requests merged with `main`, in Docker containers with no network. |
| | [agro-kubernetes](https://github.com/maciejszulia/agro-kubernetes) | Kubernetes lab on two unrooted Xperia XA2 phones, with a measured status. |
| | [dwm-bar-scripts](https://github.com/maciejszulia/dwm-bar-scripts) | Status bar scripts of my dwm desktop: weather alerts, CPU, GPU, AI usage limits. |
| Mathematics and graphs | [millennium-models](https://github.com/maciejszulia/millennium-models) | Minimal models of the 7 Millennium Prize problems. |
| | [neurophify](https://github.com/maciejszulia/neurophify) | A knowledge graph in 3D, shaped like a brain. |
| Game modding | [ghostfence](https://github.com/maciejszulia/ghostfence) | A Brutal Morrowind fork on OpenMW (C++, Lua): Stalker-style A-Life and Red Mountain blight emissions. |

Every repository, service and tool: [details](details.md).

## Open source

- **[blocksnetwork/blocks-sdk](https://github.com/blocksnetwork/blocks-sdk)**: 2 documentation pull requests ([#52](https://github.com/blocksnetwork/blocks-sdk/pull/52), [#54](https://github.com/blocksnetwork/blocks-sdk/pull/54)) and 2 bug reports ([#53](https://github.com/blocksnetwork/blocks-sdk/issues/53), [#55](https://github.com/blocksnetwork/blocks-sdk/issues/55)).
- **[incident201/brutal-morrowind](https://github.com/incident201/brutal-morrowind)**: [#17](https://github.com/incident201/brutal-morrowind/issues/17), [#18](https://github.com/incident201/brutal-morrowind/issues/18), [#19](https://github.com/incident201/brutal-morrowind/issues/19); ghostfence is my fork of this project.
- **Leonida**: pull requests, reviews with steps to reproduce and a tool proposal in a repository with 4,188 open pull requests (2026-11-23). [Case study: 1,667 pull requests in one sweep](case-studies/leonida-merge-sweep.md) | [time, energy and money saved (Polish)](case-studies/leonida-oszczednosci.pl.md).

## Code written by hand (university, 2020–2024)

I wrote this code myself during my Computer Science studies at UWM, before I worked with AI agents. The repositories keep their original commit history.

<p align="center">
  <img src="assets/ai-code-vs-human-code.jpg" alt="Meme: the same Hello World code gets a frown under the label Ai code and applause under the label Code, human-written." width="560">
</p>

- **[AiSD](https://github.com/maciejszulia/AiSD)**: algorithms and data structures in Python: linked list, queue, stack, tree, binary search tree, with tests. 49 commits, 2021–2022.
- **[po-bitbucket-copy](https://github.com/maciejszulia/po-bitbucket-copy)**: object-oriented programming in Java: 5 exercise lists, a test and exam tasks. 63 commits, 2021–2022.
- **[C-prace-domowa](https://github.com/maciejszulia/C-prace-domowa)**: structured programming in C: exercises in 3 chapters, including pointers. 2021.
- **[ProgDekl](https://github.com/maciejszulia/ProgDekl)**: declarative programming in Prolog: 10 labs and a team project. 2023.
- **[python-uwm](https://github.com/maciejszulia/python-uwm)**: Python coursework: functions and modules, files, classes, NumPy, pandas. 33 commits, 2021.
- **[Simple-Password-Generator](https://github.com/maciejszulia/Simple-Password-Generator)**: a small project of my own: a password generator with a Tkinter GUI. 2021–2023.

18 more repositories from my student years are public on [my profile](https://github.com/maciejszulia?tab=repositories).

## More

[How my models share the work](https://github.com/maciejszulia/claude-code-skills/blob/main/docs/model-routing.md) | [Every repository, service and tool](details.md) | [Code by language](details.md#languages) | [Verification record](verification.md) | [Guest data and licensing](engineering-practices.md) | [Why a request to a machine is dangerous](notes/why-ai-is-dangerous.md) | [Philosophy](https://github.com/maciejszulia/philosophy)

## Contact and links

[CV and website](https://maciejszulia.github.io) | [LinkedIn](https://www.linkedin.com/in/maciej-szulia) | [GitLab](https://gitlab.com/maciejszulia) | [Useme (freelance)](https://useme.com/pl/roles/contractor/maciej-szulia,706953/) | maciej.szulia@gmail.com

---

> As a human, I have will, attention and responsibility.

- **Hobbies:** physics, philosophy and humanism
- **Favourite book:** John Taylor, *Black Holes: The End of the Universe?*
- **Favourite math:** probability and statistics

<p align="center">
  <img src="assets/me-and-my-homeboy-thinking.jpg" alt="Two narlugas in blue water: one looks into the camera, the other leans its head on it from above." width="560">
</p>

<p align="center"><em>me and my homeboy when we think (we dont do that often, maybe an hour a week..)</em></p>
