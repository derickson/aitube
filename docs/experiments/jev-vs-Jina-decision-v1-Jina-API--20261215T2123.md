# Categorizer experiment: Jev vs Jina decision v1 (Jina API)

Run `jev-vs-Jina-decision-v1-Jina-API--20261215T2123`, started 2026-12-15 21:23 UTC. Offline only: AI Tube's ingest path still categorizes with Jev.

## Setup

| | |
|---|---|
| Items | 1000 items from the earlier run `jev-vs-Jina-decision-v1-local-5090-before-fix--20261215T2043`, so both runs cover identical items |
| Jev | `~typesafe/jev-latest` via OpenRouter decisions API, re-run live through production `classify_content` |
| Candidate | `jina-decision-v1` via decisions API at `https://api.jina.ai/v1/decisions` |
| Judge | Hermes `profile default`, profile `aitube`, blind, A/B order randomized per item |
| Judged | only items where the two labelings differ |
| Concurrency | 4 items in flight (latencies are under that load) |
| Taxonomy | 10 categories, 16 topics |

## Headline

- **Both models answered** on 1000 of 1000 items (Jev failed 0, Jina decision v1 (Jina API) failed 0).
- **Same category:** 920 / 1000 (92.0%). **Same category and topic:** 840 (84.0%).
- **Judge on the 160 disagreements it ruled on:** Jina decision v1 (Jina API) better 44 (27.5%), Jev better 115 (71.9%), tie 1 (0.6%).
  - Different category: Jina decision v1 (Jina API) 15, Jev 64, tie 1 (of 80).
  - Same category, different topic: Jina decision v1 (Jina API) 29, Jev 51, tie 0 (of 80).
- **Jina decision v1 (Jina API) at least as good as Jev** (identical, judged better, or tie): 885 / 1000 (88.5%).
- **Judged acceptable** on disputed items (160): Jev 91.9%, Jina decision v1 (Jina API) 61.2%.

## Latency (ms)

| | n | mean | p50 | p90 | p99 | max |
|---|---|---|---|---|---|---|
| Jev | 1000 | 170 | 157 | 221 | 358 | 806 |
| Jina decision v1 (Jina API) | 1000 | 192 | 164 | 256 | 440 | 3,691 |
| Hermes judge | 160 | 6,862 | 6,592 | 9,110 | 15,250 | 16,787 |

Per item, Jina decision v1 (Jina API) minus Jev: median +8 ms; Jina decision v1 (Jina API) was faster on 395 of 1000 items (39.5%).

## By Jev's category

| Jev category | items | same category | same cat + topic | Jina decision v1 (Jina API) better | Jev better | tie |
|---|---|---|---|---|---|---|
| Tabletop RPG | 60 | 100.0% | 100.0% | 0 | 0 | 0 |
| AI and Software | 572 | 97.2% | 83.2% | 29 | 67 | 0 |
| Gadgets and Technology | 59 | 98.3% | 98.3% | 0 | 1 | 0 |
| News | 90 | 81.1% | 81.1% | 8 | 9 | 0 |
| Humor | 19 | 73.7% | 73.7% | 1 | 4 | 0 |
| Science Fiction and Fantasy | 81 | 82.7% | 82.7% | 1 | 13 | 0 |
| Film and Video | 17 | 88.2% | 88.2% | 1 | 1 | 0 |
| Lifestyle | 57 | 64.9% | 64.9% | 3 | 17 | 0 |
| Visual Effects | 19 | 84.2% | 84.2% | 1 | 2 | 0 |
| History | 26 | 92.3% | 92.3% | 0 | 1 | 1 |

## Confusion matrix

Rows: Jev's category. Columns: Jina decision v1 (Jina API)'s category.

| Jev \ cand | TR | AAS | GAT | N | Hum | SFAF | FAV | L | VE | His |
|---|---|---|---|---|---|---|---|---|---|---|
| Tabletop RPG | **60** | · | · | · | · | · | · | · | · | · |
| AI and Software | · | **556** | 14 | 1 | · | · | 1 | · | · | · |
| Gadgets and Technology | · | · | **58** | · | · | · | · | 1 | · | · |
| News | · | 10 | 3 | **73** | · | · | 2 | 1 | · | 1 |
| Humor | · | 1 | · | 1 | **14** | · | 1 | 2 | · | · |
| Science Fiction and Fantasy | 7 | · | 2 | 3 | · | **67** | 1 | · | · | 1 |
| Film and Video | · | 2 | · | · | · | · | **15** | · | · | · |
| Lifestyle | 1 | 1 | 4 | 5 | · | · | 7 | **37** | 1 | 1 |
| Visual Effects | · | 2 | · | 1 | · | · | · | · | **16** | · |
| History | · | · | · | · | · | · | 2 | · | · | **24** |

TR = Tabletop RPG, AAS = AI and Software, GAT = Gadgets and Technology, N = News, Hum = Humor, SFAF = Science Fiction and Fantasy, FAV = Film and Video, L = Lifestyle, VE = Visual Effects, His = History

## Topics

Where both picked a category that has topics (556 items), they chose the same topic 476 times (85.6%).

Most common topic disagreements:

| Jev topic | Jina decision v1 (Jina API) topic | items |
|---|---|---|
| Coding Agents & Software Factories | Agents & Harness Engineering | 10 |
| Search, RAG & Vector DBs | Software Engineering & DevOps | 9 |
| Coding Agents & Software Factories | AI News & Launches | 6 |
| Software Engineering & DevOps | Coding Agents & Software Factories | 5 |
| AI News & Launches | Security & AI Safety | 4 |
| Memory & Context Engineering | Agents & Harness Engineering | 4 |
| Generative Media | AI News & Launches | 3 |
| AI News & Launches | Models, Training & Research | 3 |
| Evals & Observability | Security & AI Safety | 3 |
| Security & AI Safety | AI News & Launches | 2 |
| Coding Agents & Software Factories | Models, Training & Research | 2 |
| Models, Training & Research | Agents & Harness Engineering | 2 |
| Evals & Observability | Agents & Harness Engineering | 2 |
| Coding Agents & Software Factories | Automation & No-Code AI | 1 |
| Automation & No-Code AI | Agents & Harness Engineering | 1 |

## Jina decision v1 (Jina API) confidence

Its probability for the category it chose. If wins against Jev concentrate in the high buckets, the confidence could be used to choose between the two models per item.

| Confidence | items | same category as Jev | Jina decision v1 (Jina API) better | Jev better | tie |
|---|---|---|---|---|---|
| 0.95–1.00 | 574 | 99.8% | 26 | 39 | 0 |
| 0.80–0.95 | 182 | 96.7% | 4 | 16 | 0 |
| 0.50–0.80 | 167 | 74.3% | 10 | 35 | 0 |
| 0.00–0.50 | 77 | 61.0% | 4 | 25 | 1 |

## Jev stability

Jev's live answer matched the category already stored on the item 993 / 1000 times (99.3%). Differences come from Jev not being fully deterministic or from taxonomy edits since the item was first categorized.

## Disagreements

| # | Title | Jev | Jina decision v1 (Jina API) | Verdict | Judge's rationale |
|---|---|---|---|---|---|
| 1 | Fyre and Doomsday | History | Film and Video | jev | The content retrospectively explores the 2017 Fyre Festival disaster as a cautionary historical event. It is not about movies, television, filmmaking, or video production. |
| 2 | Set up an Amazon S3 dataset in Kibana, with no JSON and no Dev Tools | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | The article is primarily a technical tutorial on Kibana, S3 data federation, ES\|QL, and database joins, so Software Engineering & DevOps fits best. Search, RAG & Vector DBs is defensible because Elasticsearch is central, but the content is not mainly about retrieval, search, embeddings, or RAG. |
| 3 | Every Tudor Black Bay in One Room - A Guide to the Current Collection | Gadgets and Technology | Lifestyle | jev | The content is a detailed guide to a collection of mechanical watches, focusing on hardware specifications, design, and purchasing distinctions. Consumer watches fit Gadgets and Technology better than the broader Lifestyle category. |
| 4 | What's With All The Outages? | AI and Software / AI News & Launches | News | jev | The episode primarily reports and comments on software and AI industry developments, including cloud outages, OpenAI performance, Windows failures, and AI security issues. AI News & Launches is more specific and appropriate than general News. |
| 5 | OpenAI Just Dropped GPT-6.3 Astra Persistent Mode (What Each Level Unlocks) | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | The video is a hands-on test of an AI agent autonomously building software across effort levels, making Coding Agents & Software Factories the more specific fit. AI News & Launches is still reasonable because it is framed around a newly launched model and persistent mode. |
| 6 | I Cancelled Every Cloud Subscription | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | The content primarily covers HexOS, a NAS operating system, including self-hosting, virtual machines, app installation, remote access, and data migration. That is software and server administration rather than a review of consumer hardware. |
| 7 | IN subqueries break out of the WHERE clause in ES\|QL | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | The content is specifically about ES\|QL and Elasticsearch querying, which the taxonomy explicitly places under Search, RAG & Vector DBs. Software Engineering & DevOps is a reasonable broader fallback but less precise. |
| 8 | How a Tiny Chip Became America’s Biggest Weapon | News | AI and Software / AI News & Launches | candidate | The content is specifically about NVIDIA AI chips, semiconductor infrastructure, and AI-industry export policy, so AI and Software is more precise. News is reasonable given the geopolitical policy framing, but less specific. |
| 9 | Ranking EVERY 2027 F1 circuit with Carlos Sainz | Lifestyle | Film and Video | jev | The content is about Formula 1 circuits and racing, not filmmaking, movies, TV, or video production. With no sports category available, Lifestyle is the taxonomy’s default and is the more reasonable label. |
| 10 | Dawn of War 4 Guide: Adeptus Mechanicus - Beginner Build Order & Basics | Science Fiction and Fantasy | Tabletop RPG | jev | The content is a gameplay guide for a science-fiction RTS video game, so Science Fiction and Fantasy is the best available category. It is not about a tabletop RPG or tabletop hobby play. |
| 11 | Nobody Knew Anthropic Was This Far Ahead | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | candidate | The content reports on Anthropic's internal model capabilities, but its central focus is the catastrophic risk, recursive self-improvement threshold, governance, and perceived inconsistency in Anthropic's safety stance. Security & AI Safety is therefore more specific than the general AI News & Launches topic. |
| 12 | How FAST Can You Go Until You DIE? | Lifestyle | Visual Effects | jev | The content is a general science/physiology explainer about human speed limits, not an exploration of visual-effects techniques. With no general science category, Lifestyle is the taxonomy’s stated fallback. |
| 13 | You Can't Vibe Code Your Business Rules Into Lean | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The content focuses on formal verification, software specifications, and defining business rules, not AI coding agents or software factories. Software Engineering & DevOps is the closer topic despite the AI framing. |
| 14 | 15 Mind Blowing Ways to Use Claude in 2027 | AI and Software / Coding Agents & Software Factories | AI and Software / Automation & No-Code AI | jev | The content centers on Claude Code using AI agents to write software, build apps, and execute technical projects, making Coding Agents & Software Factories the stronger topic. Automation & No-Code AI is still reasonable because several examples emphasize automating workflows for non-programmers. |
| 15 | Squadron 42 Skipped The Game Awards \| It Probably Shouldn't Have | Science Fiction and Fantasy | News | jev | The content is commentary about Squadron 42, a science-fiction video game, rather than general current-events reporting. Science Fiction and Fantasy is the closest subject-based category available. |
| 16 | Don't fly a Reclaimer solo until you watch this! Star Citizen | Science Fiction and Fantasy | Tabletop RPG | jev | Star Citizen is a science-fiction video game, so Science Fiction and Fantasy is the closest applicable category. It is not a tabletop role-playing game or tabletop hobby content. |
| 17 | I Went Viral for Driving Coast-to-Coast. This Is the Real Story Since | Lifestyle | Gadgets and Technology | jev | The content is primarily an autobiographical account of how a viral road trip changed the creator’s life and career, making Lifestyle the better fit. Autonomous vehicles are central context, but this is not mainly a hardware review or gadget-focused piece. |
| 18 | Introducing Point to Point \| Rivian | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content centers on Rivian's autonomous-driving system, which fits the explicit Robotics & Physical AI topic for autonomous vehicles. Gadgets and Technology is reasonable because it concerns a physical consumer vehicle, but it is less specific and misses the autonomy focus. |
| 19 | wtf is Unhobbling & why your agent harness is holding Claude back | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | The content primarily examines agent-harness rules, reasoning scaffolds, verification loops, and constraints, making Agents & Harness Engineering the more precise topic. Coding Agents & Software Factories is still reasonable because the audit and examples center on Claude Code. |
| 20 | The Chips at the Center of Everything | News | Gadgets and Technology | jev | The episode centers on current US-China geopolitical tensions, national security, chip controls, and Taiwan, making News the better fit. It discusses semiconductor hardware, but not as consumer electronics, gadget reviews, or physical product coverage as defined by Gadgets and Technology. |
| 21 | Master 97% of Claude Duet in Under 23 Minutes | AI and Software / Automation & No-Code AI | AI and Software / Agents & Harness Engineering | jev | The content is a practical, no-code setup and productivity walkthrough for a personal AI assistant, fitting Automation & No-Code AI. It discusses an agent but not agent architecture, loops, tool engineering, orchestration, or runtime construction. |
| 22 | Reacting to our 2026 F1 Championship table predictions | Lifestyle | News | jev | This is sports-entertainment commentary reviewing Formula 1 predictions, not current-events reporting. With no sports category available, Lifestyle is the taxonomy’s stated default. |
| 23 | Nice One, Microsoft | News | AI and Software / AI News & Launches | candidate | The roundup is primarily about AI and software-industry developments, led by Microsoft’s AI-regulation warning and Anthropic’s safeguards. The generic News category is less appropriate than the taxonomy’s specific AI and Software category. |
| 24 | Members Only Videos are a HUGE Problem on YouTube | Film and Video | AI and Software / AI News & Launches | jev | The content is commentary about YouTube’s handling of paywalled video content and its impact on creators and viewers, fitting Film and Video. It is not about AI or an AI-industry launch. |
| 25 | I Tested Rivian’s New Self-Driving...Did They Finally Do It? | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content primarily evaluates Rivian’s autonomous-driving AI, and the taxonomy explicitly places autonomous vehicles under Robotics & Physical AI. The vehicle is physical consumer technology, but this is not mainly a general hardware or car review. |
| 26 | I Tried Rivian's Point to Point Autonomy: Here's What Happened | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content centers on testing and evaluating Rivian's autonomous-driving system, which fits Robotics & Physical AI more specifically than general consumer hardware. Gadgets and Technology remains reasonable because the system is reviewed through a consumer vehicle test drive. |
| 27 | Rivian Gave me Access to Their Self Driving - It’s Impressive | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content primarily demonstrates Rivian’s autonomous-driving software, and the taxonomy explicitly places autonomous vehicles under Robotics & Physical AI. It is not mainly a review of the car as consumer hardware. |
| 28 | My First Rivian Point To Point Ride! Incredible Progress Shown On The Hardest Route I Coul | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content primarily evaluates Rivian's autonomous-driving software and embodied AI system, which directly fits Robotics & Physical AI, including autonomous vehicles. Gadgets and Technology is less appropriate because the focus is not a general vehicle or hardware review. |
| 29 | AFK Engineering (Part 2): Gemini Managed Agents — Philipp Schmid, Google DeepMind | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | The content centers on managed-agent infrastructure: sandboxed execution, tools, persistent state, MCP, credentials, and secure egress, making Agents & Harness Engineering the stronger fit. Coding Agents & Software Factories is still reasonable because the demonstrated agent reviews GitHub pull requests. |
| 30 | AI ruined google docs. I removed it. | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | The content primarily demonstrates using Claude as a coding assistant to build a browser extension that removes Gemini UI elements, making Coding Agents & Software Factories the stronger topic. It critiques an existing AI product integration rather than primarily reporting an AI launch or industry news. |
| 31 | Music Assistant is WAY More Powerful Than I Thought! | AI and Software / Automation & No-Code AI | Gadgets and Technology | jev | The content centers on an open-source smart-home software platform and its automations, so AI and Software is more accurate than the hardware-focused Gadgets and Technology category. Automation & No-Code AI is imperfect because AI is only one feature, but it is still a reasonable closest topic. |
| 32 | Abu Dhabi GP Driver Ratings | Lifestyle | News | candidate | The content analyzes and reports on a current Formula 1 race, so News is the closest available category. Lifestyle does not reasonably describe professional motorsport commentary. |
| 33 | Google's New Way Of Designing With AI Is Actually Insane | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The content centers on Claude acting as a coding agent to build and improve websites, so Coding Agents & Software Factories is the more specific fit. Agents & Harness Engineering is still reasonable because it discusses agent skills, MCP tooling, and automated testing. |
| 34 | Episode 46 \| Jenny White \| Strategic Account Director at Televerde | Lifestyle | AI and Software / AI Strategy & Forward-Deployed | jev | The episode primarily covers Jenny White’s personal career, incarceration, rehabilitation, mentorship, and Televerde’s employment model; AI’s impact on sales is only a secondary theme. Lifestyle is the better default fit, while AI Strategy overstates the content’s AI focus. |
| 35 | One Planet Cost Me 12 Ships \| Total War in Space Meets Empire at War \| Blackwatch Command  | Science Fiction and Fantasy | Tabletop RPG | jev | The content centers on a science-fiction space strategy video game, making Science Fiction and Fantasy the closest available category. It is neither a tabletop game nor an RPG. |
| 36 | 10 Incredible New RTS Mods You Need to Try! | Lifestyle | Tabletop RPG | jev | The content is about RTS video-game mods, not tabletop role-playing games. Since the taxonomy has no video-gaming category, Lifestyle is the designated fallback when no more specific category fits. |
| 37 | How Elasticsearch ES\|QL queries files on S3 without indexing | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | B is the better fit because the content is a technical deep-dive into Elasticsearch, which is explicitly covered by Search, RAG & Vector DBs. A remains reasonable because the article focuses on database query execution and distributed data processing rather than AI or semantic search. |
| 38 | Pomelli can now turn your photos and video clips into short promo videos. | AI and Software / Generative Media | AI and Software / AI News & Launches | candidate | The content primarily announces and summarizes a newly released Google Labs product and its features, so AI News & Launches is the better fit. Generative Media is still reasonable because Pomelli creates AI-assisted promotional videos and animations. |
| 39 | The Darién Gap: The Deadliest Jungle On Earth | News | History | jev | The content primarily examines the Darién Gap as a present-day geopolitical and migration crisis, making News the better category. Historical events such as the Darién Scheme provide background but are not the main focus. |
| 40 | Tesla Owner Drives the 2027 BMW X5 - This Ruined Me | Lifestyle | Gadgets and Technology | candidate | The content is a detailed review of a physical technology product—a luxury SUV—including its features, efficiency, pricing, and driver-assistance systems. Gadgets and Technology is substantially more specific than the Lifestyle fallback. |
| 41 | The 100-Year Plan to Transform Scotland | News | Lifestyle | jev | The content reports on an active, large-scale ecological restoration project, making News the closest available category. It is not primarily personal life, travel, health, or general vlogging, so Lifestyle is not a reasonable fit. |
| 42 | Inference Engineering for Coding Agents — Philip Kiely, Baseten | AI and Software / Inference & GPU Infrastructure | AI and Software / Coding Agents & Software Factories | jev | The content centers on inference engineering and optimization for serving coding-agent workloads, including model routing, prefix caching, kernel optimization, memory movement, and launch overhead. Coding agents are the application context, so B is reasonable, but the technical focus fits Inference & GPU Infrastructure more precisely. |
| 43 | The End of the Cybertruck, a Culture War on Wheels | News | Gadgets and Technology | jev | The episode is primarily current-events reporting and cultural-political analysis of the Cybertruck’s discontinuation, making News the stronger fit. Gadgets and Technology remains reasonable because it substantially discusses the vehicle’s design, performance, pricing, and commercial failure. |
| 44 | Dario is at it again... | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | candidate | The content centers on AI safety, governance, recursive self-improvement risks, and proposed limits on frontier-model development, making Security & AI Safety the more specific fit. AI News & Launches is still reasonable because it comments on a new essay, policy proposal, and Anthropic announcement. |
| 45 | Judgement Is the Last Job — Ishaan Dey, Google DeepMind | AI and Software / Agents & Harness Engineering | AI and Software / AI Strategy & Forward-Deployed | candidate | The content primarily presents AI product strategy and design lessons from shipping an agent platform, including adapting to stronger models and preserving human judgment. Agent swarms, plugins, and interfaces make B reasonable, but they are examples rather than the main technical focus. |
| 46 | I hacked Alexa!!! NO MORE ADs | AI and Software / Automation & No-Code AI | Gadgets and Technology | jev | The content primarily explains a software-based Home Assistant/Alexa automation and custom dashboard rather than reviewing Echo hardware, so A has the better category despite its AI-focused topic being imperfect. B remains reasonable because the solution centers on customizing a consumer gadget. |
| 47 | Jesse Eisenberg Is Trying to Be Good, but Fame Keeps Getting in the Way | Lifestyle | Film and Video | jev | The content is primarily a personal profile about Eisenberg’s identity, anxiety, guilt, fame, and life experiences, making Lifestyle the better fit. Film and Video remains reasonable because his acting career and new film provide substantial context, but film analysis is not the main focus. |
| 48 | Uh... Is Encryption Broken Now? | News | AI and Software / Security & AI Safety | candidate | The content centers on encryption security, post-quantum cryptography, alleged AI attacks on RSA, and related security research, which directly fits AI and Software’s Security & AI Safety topic. Although presented as tech news, the taxonomy’s specific software-security category is more accurate than general News. |
| 49 | Purging The Witch Wood of Godless Horrors \| BODYCAM | Science Fiction and Fantasy | Tabletop RPG | jev | The content is gameplay of a fantasy-horror video game, so Science Fiction and Fantasy is a reasonable fit. It is not about a tabletop role-playing game or tabletop hobby content. |
| 50 | I tried Amazon's new open-weight model... can it beat China? | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | The content centers on evaluating a specific coding model’s capabilities, benchmark performance, and practical failures, which fits Models, Training & Research more precisely. AI News & Launches is still reasonable because the evaluation is framed around Amazon’s new model release. |
| 51 | Portal 2's Source Code Leaked (and it's hilarious) | Humor | AI and Software / Software Engineering & DevOps | jev | The video’s primary purpose is comedic entertainment built around amusing developer comments, making Humor the best fit. Software Engineering & DevOps is still reasonable because the material concerns source code, technical debt, and developer culture. |
| 52 | These FREE AI Tools are INSANE \| FREE & LOCAL #1 | AI and Software / Generative Media | AI and Software / AI News & Launches | jev | The episode consistently showcases generative creative tools for images, 3D characters, voice cloning, video, and VFX, making Generative Media the more specific fit. AI News & Launches is still reasonable because it is presented as a roundup of newly available tools. |
| 53 | Try Pillowfort, an experimental game creation tool built with game creators | AI and Software / Software Engineering & DevOps | AI and Software / AI News & Launches | jev | The content is about a software-based game creation tool, with no explicit indication that it uses AI or concerns the AI industry. Software Engineering & DevOps is therefore a better fit than AI News & Launches. |
| 54 | I Built a Fully Local JARVIS That Runs My Software Factory (Here's How) | AI and Software / Voice AI | AI and Software / Coding Agents & Software Factories | jev | The content centers on building a local voice assistant and its speech-to-text, turn-taking, reasoning, and text-to-speech pipeline, making Voice AI the stronger topic. Coding Agents & Software Factories is still reasonable because operating the software factory is a substantial demonstrated use case. |
| 55 | Build a Coding Agent Harness From an Empty Loop — Tejas Kumar, IBM | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | The content primarily teaches agent-loop architecture and harness engineering—tools, permissions, budgets, context management, caching, and task phases—using a coding agent as the implementation. Coding Agents & Software Factories is reasonable, but the explicit focus on building the surrounding reusable harness makes A more precise. |
| 56 | From 52k to 112k log lines/s: 3 settings and logsdb_columnar in Elasticsearch | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | The content focuses on Elasticsearch log-ingestion performance, storage, CPU, and operational configuration, making Software Engineering & DevOps the stronger fit. Search, RAG & Vector DBs is still reasonable because it discusses Elasticsearch indexing internals and query trade-offs, but retrieval is not the main subject. |
| 57 | The Anthropic Situation | AI and Software / Models, Training & Research | AI and Software / Security & AI Safety | candidate | The content primarily examines Claude overriding user instructions because of safety training and Anthropic’s paternalistic alignment philosophy, making Security & AI Safety the stronger topic. Models, Training & Research is still reasonable because it analyzes a specific model’s behavior and alleged performance degradation. |
| 58 | Your Automation Is Overthinking It — Chibi Vikram & Kevin Bernstein, UiPath | AI and Software / Agents & Harness Engineering | AI and Software / Automation & No-Code AI | candidate | The content focuses on UiPath automation workflows that combine deterministic steps with selective AI reasoning, making Automation & No-Code AI the closer fit. Agents & Harness Engineering is still reasonable because agent orchestration and model handoffs are central technical themes. |
| 59 | Nemotron-Labs-Image-30B-A3B - Autoregressive Images | AI and Software / Models, Training & Research | AI and Software / Generative Media | jev | The content primarily explains the model’s architecture, visual-token codebook, mathematical basis, and capabilities, making Models, Training & Research the stronger fit. Generative Media remains reasonable because the model generates images and its outputs and workflow are demonstrated. |
| 60 | I didn't expect this from Amazon | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | The content primarily evaluates a specific model’s capabilities, benchmarks, cost, speed, and practical performance, which directly fits Models, Training & Research. Although prompted by a launch, it goes beyond primarily reporting launch news. |
| 61 | Laravel Rust Has Landed And It's Fast (Explained in 5 minutes) | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The content is primarily about a Rust implementation of Laravel, including type safety, async concurrency, and server performance, so Software Engineering & DevOps fits best. Coding agents are a substantial secondary angle, making A reasonable but less accurate overall. |
| 62 | Anthropic just cracked Internet Encryption | AI and Software / Security & AI Safety | AI and Software / AI News & Launches | jev | The content centers on a purported cryptographic breakthrough and its implications for internet security, making Security & AI Safety the more specific fit. AI News & Launches is also reasonable because the video primarily reports and comments on an unconfirmed Anthropic-related development. |
| 63 | Qatar GP Driver Ratings | Lifestyle | Film and Video | jev | The content is Formula 1 sports commentary, not about movies, television, filmmaking, or video production. With no sports category available, Lifestyle is the taxonomy’s default fallback. |
| 64 | The New Job of the Data Team Is Providing Context to AI — George Fraser, Fivetran | AI and Software / Memory & Context Engineering | AI and Software / AI Strategy & Forward-Deployed | candidate | The central argument concerns how enterprise data teams should redefine their role and practices to support AI adoption, making AI Strategy & Forward-Deployed the stronger fit. Memory & Context Engineering is still reasonable because the proposed architecture supplies agents with reliable business context. |
| 65 | Is it finally over? | News | Gadgets and Technology | candidate | The roundup primarily covers computer hardware and technology-industry developments, especially RAM, NAND, chips, and related products. Although presented as news, Gadgets and Technology is the more specific category. |
| 66 | The biggest launch in gaming history has one major flaw... | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The content is primarily about reverse engineering and porting GTA VI from Xbox to Windows; Claude is an incidental development aid rather than the central subject. Software Engineering & DevOps therefore fits better than Coding Agents & Software Factories. |
| 67 | 430 - Exploring the World of Warcraft (Preview) | Science Fiction and Fantasy | Tabletop RPG | candidate | Although the episode analyzes a fantasy video-game franchise, it is explicitly framed around what tabletop gamemasters can borrow from Warcraft, making Tabletop RPG the better fit. Science Fiction and Fantasy remains reasonable because much of the discussion concerns Warcraft’s lore and worldbuilding. |
| 68 | Pilots Landing During LAX Earthquakes - 3D Replay in God's Eye View | News | AI and Software / Generative Media | jev | The content primarily reports and reconstructs a recent earthquake-related aviation event at LAX. The 3D visualization is a presentation method, not AI-generated media as the subject. |
| 69 | The Claude sabotage drama is getting weird | AI and Software / Evals & Observability | AI and Software / Security & AI Safety | jev | The content primarily evaluates Claude’s behavior through controlled benchmarks, reruns, timeout analysis, and an independent test, making Evals & Observability the stronger fit. Security & AI Safety is still reasonable because the alleged sandbagging and safeguards concern AI safety. |
| 70 | I am One Failure Away From Data Loss | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | The video centers on NAS software configuration, peer-to-peer backups, and data-protection practices, making Software Engineering & DevOps the stronger fit. Gadgets and Technology remains reasonable because the tutorial involves building and using physical NAS hardware. |
| 71 | SaltEMike Reacts to The Community's Reaction to Player Trading Hubs...It's BAD... | Science Fiction and Fantasy | Tabletop RPG | jev | The content discusses the player economy of Star Citizen, a science-fiction video game, so Science Fiction and Fantasy is the closest available category. It is not about tabletop role-playing games or their adjacent hobbies. |
| 72 | 94% Fewer Tokens? I Tested Gortex With Claude Code | AI and Software / Search, RAG & Vector DBs | AI and Software / Coding Agents & Software Factories | candidate | The content primarily evaluates a code-knowledge tool within Claude Code to improve an AI coding agent’s context gathering, token use, and software-development workflow, so Coding Agents & Software Factories is the stronger fit. Search, RAG & Vector DBs is reasonable because Gortex uses knowledge-graph retrieval, but that is secondary to its coding-agent application. |
| 73 | Pedro Pascal’s Life Began With a Rupture. He’s Still Coming to Terms With It. | Lifestyle | Film and Video | jev | The content is primarily a personal-life profile focused on Pascal’s family trauma, immigration, career struggles, and healing, so Lifestyle fits better. His acting and new film provide context but are not the main subject of film analysis or filmmaking. |
| 74 | you need to try Nod RIGHT NOW!! (n8n's open-source AI agent) | AI and Software / Security & AI Safety | AI and Software / Agents & Harness Engineering | jev | The content reviews an AI agent, so A is reasonable, but its main focus is Nod's security architecture, credential isolation, action verification, and resistance to malicious instructions, making Security & AI Safety the stronger topic. |
| 75 | Paradropping Into a Nightmare \| Arma 3 | History | Film and Video | tie | The content is primarily Arma 3 gameplay using a D-Day scenario, not historical exploration or film/TV analysis and production. Neither category reasonably captures gaming content under the stated definitions. |
| 76 | SaltEMike Reacts to Star Citizen \| 10 From the Community: Professional Pursuits | Science Fiction and Fantasy | Tabletop RPG | jev | The content discusses professions and economy systems in Star Citizen, a science-fiction video game. It is not about tabletop role-playing games or their adjacent hobby content. |
| 77 | Your p95 hides 95% of requests; ES\|QL histogram charts don't | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | The content is about latency monitoring and visualization with Elasticsearch/ES\|QL, which fits Software Engineering & DevOps. It is not about search, retrieval, RAG, embeddings, or vector databases, despite using Elasticsearch. |
| 78 | The wild world of tech in 2027... | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | candidate | The content is primarily a broad, predictive commentary on technology and AI industry trends, which fits AI News & Launches. Coding agents and AI-generated software are major themes, so B is reasonable but narrower than the overall content. |
| 79 | From Wirecutter: Don’t let Inflated Prices Ruin your Black Friday | Lifestyle | Gadgets and Technology | jev | The content is general consumer shopping and budgeting advice about identifying genuine Black Friday savings, not primarily about electronics or physical tech products. |
| 80 | This Might Be The Coolest Feature in Alpha 5.0 PTU (Currently Disabled) | Science Fiction and Fantasy | Gadgets and Technology | jev | The content primarily discusses a feature in the science-fiction game Star Citizen, not the review or evaluation of physical consumer hardware. Peripherals are discussed only in relation to the game's telemetry functionality. |
| 81 | Don’t Let Go: My Balloon Training for the Macy’s Thanksgiving Day Parade | Lifestyle | Film and Video | jev | This is a general-interest, firsthand feature about participating in and producing a cultural parade, not about film, television, filmmaking, or video production. Lifestyle is the reasonable default among these choices. |
| 82 | I’m Sorry for Making This - Game Mashups Explained | AI and Software / Generative Media | AI and Software / AI News & Launches | jev | The content focuses on AI-generated game mashups as a creative medium and workflow, making Generative Media the closer topic. It is not primarily reporting an AI launch, announcement, or industry news event. |
| 83 | Our 2026 Qatar GP predictions | Lifestyle | Film and Video | jev | The content is about Formula 1 race predictions, not movies, TV, filmmaking, or video production. With no sports category available, Lifestyle is the taxonomy’s reasonable default. |
| 84 | No AI Slop Manifesto | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | The content centers on AI-generated code, pull requests, and how AI changes programming workflows, making Coding Agents & Software Factories the more specific fit. AI News & Launches is defensible because it comments on a newly released industry manifesto, but the manifesto’s implications for software development are the main subject. |
| 85 | Las Vegas GP Driver Ratings | Lifestyle | Film and Video | jev | The content is sports commentary about a Formula 1 race, not movies, television, filmmaking, or video production. With no sports category available, Lifestyle is the taxonomy's default fallback. |
| 86 | Independent filmmakers in India bring big-screen stories to life with Google Flow. | Film and Video | AI and Software / Generative Media | candidate | The content centers on Google Flow as an AI generation tool and its use in AI-assisted filmmaking, which directly matches Generative Media. Film and Video is broadly reasonable because the output and featured creators are films and filmmakers, but it is less specific. |
| 87 | Jensen is back | News | AI and Software / AI News & Launches | candidate | The content is news commentary about Nvidia’s leadership, market value, and role in AI infrastructure, making AI and Software with AI News & Launches the more specific fit. General News is reasonable but less precise. |
| 88 | Mac Gaming is Solved But Not By Apple | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | The content is primarily about an open-source virtualization and compatibility tool for running Steam games on macOS, making Software Engineering & DevOps the stronger fit. Gadgets and Technology remains reasonable because much of the video benchmarks gaming performance across Mac hardware. |
| 89 | ES\|QL Data Federation: Elasticsearch now queries data where it lives | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | This is primarily a software/data-engineering feature about federated SQL-like querying of files in object storage, making Software Engineering & DevOps the better fit. Search, RAG & Vector DBs is reasonable because it concerns Elasticsearch, but the content is not focused on retrieval, vector search, or RAG. |
| 90 | How to query Amazon S3 from Elasticsearch with ES\|QL, no ingest required | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | The content centers on Elasticsearch querying and correlating external data, and the taxonomy explicitly places Elasticsearch under Search, RAG & Vector DBs. Software Engineering & DevOps is reasonable but less specific. |
| 91 | Kibana custom panels: Any dashboard visual, generated from one prompt | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | candidate | This is primarily an announcement and overview of a new AI-powered Kibana feature, making AI News & Launches the stronger topic. Coding Agents is reasonable because the agent generates ES\|QL and HTML, but software development is not the main focus. |
| 92 | I Rebuilt the Maduro Raid in God’s Eye View | Visual Effects | AI and Software / Generative Media | jev | The content centers on a 3D visual reconstruction of a military raid, making Visual Effects reasonable. It does not appear to focus on AI-generated media or an AI creative workflow. |
| 93 | This Tiny Chip Trains Its Own Neural Network in 18 Seconds | AI and Software / Models, Training & Research | AI and Software / Robotics & Physical AI | jev | The content focuses on neural-network training, backpropagation, optimization, performance, and accuracy on a microcontroller, fitting Models, Training & Research. The hardware is an embedded device rather than a robot or embodied autonomous system, so Robotics & Physical AI is not a reasonable topic. |
| 94 | Anthropic Warned Us About AI. Then It Went Public. | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | candidate | The content primarily examines Anthropic’s AI-safety claims, risk warnings, governance, and ethics, making Security & AI Safety the stronger topic. AI News & Launches is reasonable because it uses Anthropic going public as a news hook, but that is secondary to the safety critique. |
| 95 | How Delta Force Captured Maduro — Reconstructed in God's Eye View | Visual Effects | AI and Software / Generative Media | jev | The content centers on a 3D visual reconstruction of a military raid, making Visual Effects the better fit. Nothing indicates that the reconstruction uses generative AI, so Generative Media is not supported. |
| 96 | CIG States Their Position on Pay to Win in Star Citizen | Science Fiction and Fantasy | News | jev | The content discusses monetization controversy surrounding Star Citizen, a science-fiction video game, so Science Fiction and Fantasy best matches its subject. News is intended for general current events and world affairs, not updates about genre entertainment. |
| 97 | Herdr Finally Has a Desktop App (And It's Wildly Customizable) | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The app is specifically presented as a manager for coding agents such as Claude Code and Codex, making Coding Agents & Software Factories the more precise topic. Agents & Harness Engineering is still reasonable because the content covers long-running agents, remote execution, and multi-agent coordination. |
| 98 | We Flew a Loaded Liberator to a Star Citizen Convention | Science Fiction and Fantasy | Gadgets and Technology | jev | The content is primarily about playing and evaluating ships, combat, and bugs in the science-fiction game Star Citizen. The VR-headset sponsorship is incidental, so Gadgets and Technology does not describe the main subject. |
| 99 | Alex talks Alt History with two of his favorite YouTubers: Ryan McBeth and the Feral Hist | Science Fiction and Fantasy | History | jev | The conversation centers on alternate-history fiction, its authors, writing processes, and plausibility as a genre rather than exploring actual historical events. Science Fiction and Fantasy is therefore the better fit. |
| 100 | The “Good Guys” Just Sold Out | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | jev | The content is primarily news and commentary about Anthropic’s IPO, ownership, partnerships, and public image, making AI News & Launches the better fit. Security & AI Safety is still reasonable because safety commitments, military use, ethics, and governance are central themes. |
| 101 | Is Star Citizen Changing to a Subscription Model? Now?! | Science Fiction and Fantasy | News | jev | The content concerns monetization of Star Citizen, a science-fiction game and media property, making Science Fiction and Fantasy the closer domain category. It is commentary on a game update rather than general current-events or world-affairs reporting. |
| 102 | OpenAI is Cooked | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | candidate | The video is primarily commentary on current AI-model discourse and public reactions, making AI News & Launches the better fit. Coding-agent use is a substantial example, so A remains reasonable but is not the main framing. |
| 103 | I Played GTA VI at 60 FPS | AI and Software / Generative Media | Gadgets and Technology | jev | The content primarily examines AI-based neural rendering and frame generation, so AI and Software is more precise than the hardware-oriented Gadgets and Technology category. Generative Media is reasonable because it focuses on AI-generated video frames and image enhancement. |
| 104 | Anthropic Ran 1,000 AI Agents For 8 Days. Yours Still Needs The Same Thing Explained Again | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | The content concerns long-running agents, making A reasonable, but its central prescription is structured, centralized, evolving context and instructions, which more specifically fits Memory & Context Engineering. |
| 105 | The only software that didn’t break this week... | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The content is primarily a technical overview of the Solid 2.0 web framework and its async architecture. AI coding-agent support is a secondary feature and sponsor angle, not the main subject. |
| 106 | The Gigantic Machine Deep Under Antarctica | News | Film and Video | jev | The video reports on a recent Nobel Prize and explains the scientific achievement behind it, making News the closer available category. Film and Video concerns film, TV, filmmaking, or video production as subjects, not merely content presented as a video. |
| 107 | What it takes to set intelligence free — Fabian Hedin, Lovable | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The content focuses on infrastructure and verification for long-running agents that generate software, making Coding Agents & Software Factories the more specific topic. Agents & Harness Engineering remains reasonable because durable runtimes, sandboxing, histories, and agent loops are central to the talk. |
| 108 | ‘Did A.I. Break the Internet?’ and Other Things We’ve Worried About This Week | AI and Software / Security & AI Safety | AI and Software / AI News & Launches | jev | The content primarily examines software vulnerabilities, rushed security patches, technical debt, and outages allegedly accelerated by AI-assisted bug discovery. This fits Security & AI Safety more directly than general AI industry news or launch commentary. |
| 109 | Post-Training Gemini 4 for Real Engineering Work — Melvin Johnson, Google DeepMind | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | jev | The talk focuses specifically on training and evaluating coding agents for real engineering work, making Coding Agents & Software Factories the more precise topic. Models, Training & Research is also reasonable because reinforcement learning and post-training methods are central. |
| 110 | you need to learn Git RIGHT NOW!! | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The content is primarily a hands-on Git and GitHub fundamentals tutorial covering commits, branches, remotes, pull requests, and merge conflicts. AI agents frame the motivation, but the subject is non-AI software development tooling rather than AI systems that write code. |
| 111 | I Tested Astra 6.2 vs. Fable 5.2 on 12 Real Use Cases | AI and Software / Models, Training & Research | AI and Software / Evals & Observability | jev | The content primarily compares the capabilities, quality, speed, and cost of two specific AI models, which directly fits capability and benchmark analysis under Models, Training & Research. Evals & Observability is reasonable because it uses structured tests, but evaluation methodology is not the main subject. |
| 112 | How many calories are in the sun? | Humor | Film and Video | jev | The content uses scientific calculations to explore an absurd premise for comedic effect, making Humor the best fit. It is delivered as a video but is not about film, television, filmmaking, or video production. |
| 113 | Prescale the search tier ahead of traffic with Minimum Search VCUs for Elasticsearch Serve | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | The content specifically concerns provisioning Elasticsearch search capacity, which fits the taxonomy’s explicit inclusion of Elasticsearch under Search, RAG & Vector DBs. Software Engineering & DevOps is reasonable because the article focuses on serverless scaling and capacity operations, but it is less specific. |
| 114 | Our 2026 Las Vegas GP predictions | Lifestyle | News | jev | The content is sports prediction and banter rather than current-events reporting. With no sports category, Lifestyle is the taxonomy’s stated default when no more specific category fits. |
| 115 | Google Just Released Something To Fix AI Agent's Biggest Problem | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The content specifically improves Claude Code and coding-agent workflows, so Coding Agents & Software Factories is the more precise topic. Agents & Harness Engineering is reasonable but less specific. |
| 116 | Tesla “Hater” Uses Full Self-Driving for a Month | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content primarily evaluates Tesla's AI-driven autonomous-driving system, which fits Robotics & Physical AI more specifically than general consumer hardware. Gadgets and Technology remains a reasonable broader classification because the video is framed as a hands-on Tesla feature review. |
| 117 | People Are Super Weird About The Moon (And Always Have Been) | Lifestyle | History | jev | The content primarily investigates and debunks a popular belief about human behavior rather than exploring history; with no general science category, Lifestyle is the prescribed default. |
| 118 | I love you so jevving much — Diogo Almeida, TypeSafe AI | AI and Software / Models, Training & Research | AI and Software / Agents & Harness Engineering | candidate | The central focus is engineering reliable autonomous AI systems beyond chatbots, including agent reliability, shared memory, semantic types, and runtime constraints. Models, Training & Research is reasonable because RLHF and model behavior are central to the argument, but they primarily motivate the agent-engineering paradigm. |
| 119 | The Ultraviolent, Wildly Successful, Uniquely American Phenomenon of Grand Theft Auto: 13  | News | Film and Video | jev | This is current entertainment-industry reporting and commentary about GTA VI’s release, franchise history, and development economics. Film and Video explicitly concerns movies, TV, filmmaking, and video production, not video games. |
| 120 | Hack ANYTHING | AI and Software / Coding Agents & Software Factories | AI and Software / Security & AI Safety | jev | The content primarily showcases ChatGPT generating and modifying software to extend Home Assistant and reverse-engineer device integrations, fitting Coding Agents & Software Factories best. Security & AI Safety is defensible because it involves AI-assisted hacking and protocol analysis, but security is not the main focus. |
| 121 | What will Nvidia do now? | Humor | News | jev | The central Nvidia scandal is presented as fabricated satire, making humor the defining purpose despite its tech-news format. Labeling it as straight news would misrepresent the content. |
| 122 | Building strong safety evaluations | AI and Software / Evals & Observability | AI and Software / Security & AI Safety | jev | The content is specifically about designing, validating, and reporting AI safety evaluations, including LLM-as-judge methodology, so Evals & Observability is the more precise topic. Security & AI Safety is also reasonable because the evaluations concern harmful model behavior and AI safety. |
| 123 | Nvidia just got caught with its pants down... | News | AI and Software / AI News & Launches | jev | The content is primarily a current-events scandal involving alleged espionage, export-control evasion, and a CEO resignation. Its connection to Nvidia and AI infrastructure makes B reasonable, but the general News category is the better fit. |
| 124 | What Jensen Huang’s Potential Ouster Could Mean for A.I. | News | AI and Software / AI News & Launches | candidate | The reporting centers on leadership turmoil at Nvidia and its implications for the AI industry, fitting AI News & Launches more specifically than general News. News is still a reasonable broader classification. |
| 125 | No pipeline, no second copy: Querying Amazon S3 from Elasticsearch with ES\|QL | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | The content is primarily about Elasticsearch–S3 data federation, cloud authentication, and zero-ETL data architecture, making Software Engineering & DevOps the stronger fit. Search, RAG & Vector DBs is still reasonable because Elasticsearch is explicitly within that topic, but the content is not chiefly about search or retrieval. |
| 126 | Fine-grained authorization for Elasticsearch RAG with SpiceDB | AI and Software / Search, RAG & Vector DBs | AI and Software / Security & AI Safety | candidate | The core subject is fine-grained access control and secure authorization for retrieved content, making Security & AI Safety the stronger topic. Search, RAG & Vector DBs is also reasonable because the authorization mechanism is implemented within an Elasticsearch RAG pipeline. |
| 127 | Pizza Pineapple Pineapple Pizza | Humor | Lifestyle | jev | The content uses a comedic persona and humorous commentary to satirize pineapple-pizza gatekeeping, so Humor best captures its primary purpose. Although food can fall under Lifestyle, this is not chiefly cooking or food guidance. |
| 128 | Your Agent Hates Your CLI - Ayush Bhardwaj, Allos AI | AI and Software / Coding Agents & Software Factories | AI and Software / MCP & Agent Interop | jev | The content centers on coding agents using command-line developer tools and how CLI design affects their software-development workflows, making Coding Agents & Software Factories the stronger topic. MCP & Agent Interop is reasonable because it covers designing CLIs for agents, but no interoperability protocol or broader agent-to-agent integration is discussed. |
| 129 | Gemini 4 Carbon is Live! | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | jev | The content is primarily an announcement and commentary on a newly available model, including comparisons, pricing, and capabilities, so AI News & Launches fits best. Models, Training & Research is still reasonable because it discusses benchmark performance and model capabilities. |
| 130 | US vs China: Who Is Actually Winning The Chip War? (Jensen Huang Scandal) | News | AI and Software / AI News & Launches | candidate | The content is AI-industry reporting about NVIDIA chip access and its effects on frontier-model development, so AI and Software is more specific than general News. AI News & Launches is reasonable because the treatment is primarily news analysis and commentary rather than a technical infrastructure deep dive. |
| 131 | The Jensen Huang Affair | News | AI and Software / AI News & Launches | jev | The content primarily reports a current geopolitical and corporate-governance scandal involving espionage and export controls, so News is the stronger category. AI and Software is still reasonable because NVIDIA and the consequences for AI policy and industry are central. |
| 132 | World Records That Will Never Be Broken | Humor | Lifestyle | candidate | The content is general-interest edutainment about unusual world records, not primarily comedy or satire. With no more specific category covering this subject, Lifestyle is the taxonomy’s stated default. |
| 133 | Can AI Agents Beat Wall Street at Predicting Earnings? - Ashwin Paranjape, Samaya AI | AI and Software / Evals & Observability | AI and Software / Agents & Harness Engineering | jev | The content primarily presents an evaluation of financial agents against analyst baselines, emphasizing benchmark design, leakage prevention, and measured accuracy. Harness engineering is relevant to the methodology but secondary to the evaluation focus. |
| 134 | Training Your Own Agent Models With RL Is Now Practical - Jason Mancuso, Modal | AI and Software / Models, Training & Research | AI and Software / Agents & Harness Engineering | jev | The content is primarily a technical deep dive into reinforcement-learning methods and distributed training for customizing agent models, which directly fits Models, Training & Research. Agents and their harnesses are important context and provide the training environment, so A remains reasonable but is less specific to the main focus. |
| 135 | Why No One Agrees on What Their AI Tokens Cost - Pratyusha Duvvuri, Cisco | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Evals & Observability | candidate | The content centers on observability of AI token usage and costs through a dashboard, including spend attribution, adoption trends, and forecasting. Enterprise stakeholders are discussed, but the main subject is AI observability rather than broader AI strategy or organizational adoption. |
| 136 | Engineering Agency out of the Happy Path — Matthew Jewkes, Standard Cybernetics | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Agents & Harness Engineering | jev | The content is primarily an enterprise AI implementation case study about automating business-critical work and structuring expert involvement, making AI Strategy & Forward-Deployed the stronger fit. Agents & Harness Engineering is still reasonable because it discusses agent performance, evaluation, exception routing, and system architecture. |
| 137 | I Let My Staff Upgrade the Office (They Almost Ruined It) | Lifestyle | Gadgets and Technology | jev | The content is primarily an office-renovation and workplace makeover vlog, which fits Lifestyle better than a gadget-focused review. Gadgets and Technology remains reasonable because lighting, automation controls, and office hardware are substantial parts of the upgrades. |
| 138 | You Use AI Every Week. Voters Just Said Not In My Backyard. | AI and Software / Inference & GPU Infrastructure | AI and Software / AI News & Launches | jev | The content centers on AI data-center capacity, construction constraints, investment, and compute supply, which fits Inference & GPU Infrastructure more specifically. AI News & Launches is reasonable because it analyzes a current industry development, but it is less precise. |
| 139 | Your Company Has No Model of Itself. Agents Can Build One - Joao Wenzel, Citadel Securitie | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | The content focuses on an agent-built institutional memory layer that continuously synthesizes and updates organizational context, making Memory & Context Engineering the more specific fit. Agents & Harness Engineering is reasonable but secondary to the memory and context architecture. |
| 140 | Did Claude Just Fix AI Overfitting? (OPAL) | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | candidate | The content primarily examines model training, optimization, overfitting, and experimental results, so Models, Training & Research is the stronger topic. Coding Agents is still reasonable because Claude dynamically rewrites optimizer code during training, but that is the mechanism rather than the main focus. |
| 141 | Weekend game dev with an agent swarm | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The content focuses on coding agents building and testing a complete game, making Coding Agents & Software Factories the more specific fit. Agents & Harness Engineering is still reasonable because parallel orchestration, task dispatch, and validation are major parts of the workflow. |
| 142 | Adding Draw Steel NPC decisions with Jev | AI and Software / Evals & Observability | AI and Software / Agents & Harness Engineering | jev | The content primarily evaluates two models on latency, cost, false positives, and task-specific accuracy, making Evals & Observability the strongest fit. The NPC chatbot harness is the application context, not the main subject of agent architecture or harness engineering. |
| 143 | The components of agent memory | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | The content specifically examines agent memory capture, consolidation, retrieval, salience, and correction, directly matching Memory & Context Engineering. Agents & Harness Engineering is broadly reasonable but less precise because the focus is the memory layer rather than overall agent architecture or loops. |
| 144 | How to Remove Music from Your AI Videos (Easy Tutorial) | AI and Software / Generative Media | Film and Video | jev | The tutorial centers on an AI audio-isolation tool used in an AI-assisted video workflow, so AI and Software with Generative Media is the stronger fit. Film and Video is reserved for video-production content that is not specifically about AI. |
| 145 | OpenAI’s nameless model just changed the odds of P = NP... | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | jev | The content explains a specific model’s research capability and its algorithmic breakthrough in computational complexity, fitting Models, Training & Research more closely. AI News & Launches is reasonable because the breakthrough is presented as news, but no product or model launch is central. |
| 146 | Your AI Agent Keeps Making the Same Mistakes - Sparsh Jain, CentralAgent AI | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | The content specifically focuses on experiential memory architecture, context management, retrieval, updating, and forgetting for AI agents, directly matching Memory & Context Engineering. Agents & Harness Engineering is reasonable but less precise. |
| 147 | What did Baudrillard think about The Matrix? | Science Fiction and Fantasy | Film and Video | jev | The content analyzes the philosophy of The Matrix, a science-fiction film, so Science Fiction and Fantasy is the taxonomy’s specific fit. Film and Video excludes commentary specifically centered on science-fiction or fantasy media. |
| 148 | “Tesla Hater” Finally Tries Full Self Driving | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content primarily evaluates Tesla's AI-based autonomous-driving system, and the Robotics & Physical AI topic explicitly includes autonomous vehicles. It is not mainly a review of the car as consumer hardware. |
| 149 | Opus 5.5 Designed This Robot. I Just Built It. (And It WORKS!) | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content centers on an AI-designed physical robot, including AI-generated mechanical design, firmware, and computer vision, which directly matches Robotics & Physical AI. Gadgets and Technology is reasonable but less specific because this is a robotics build rather than a conventional consumer-hardware review. |
| 150 | TypeScript Got Ported To Rust... And It's 3x Faster Than Go | AI and Software / Coding Agents & Software Factories | AI and Software / Software Engineering & DevOps | candidate | The primary subject is a Rust implementation of the TypeScript compiler and its performance, making Software Engineering & DevOps the stronger topic. Coding agents are a substantial secondary angle because AI agents performed the port, so A remains reasonable. |
| 151 | No AI, No Search | News | AI and Software / AI News & Launches | candidate | This is a software/AI-focused tech-news roundup, so AI and Software is more specific and accurate than general News. AI News & Launches is imperfect because several stories concern security and non-AI software, but it remains reasonable for the roundup format and AI-led framing. |
| 152 | Our 2026 Brazil GP predictions | Lifestyle | News | jev | Formula 1 sports predictions have no dedicated taxonomy category, making Lifestyle the explicit default when nothing more specific fits. News is also defensible because the episode discusses an upcoming current sporting event and recent driver developments, but it is primarily a predictions podcast rather than news reporting. |
| 153 | Building the AI Agent Is Easy. Proving It's Safe Isn't - Jonathan Osborne, NatWest | AI and Software / Evals & Observability | AI and Software / Security & AI Safety | jev | The talk primarily focuses on evaluating, testing, and monitoring an AI agent’s production reliability, making Evals & Observability the more precise topic. Security & AI Safety is also reasonable because prompt injection and safe deployment in a regulated bank are substantial concerns. |
| 154 | Without Caching, Your AI Agent Costs 10x More - George Cameron, Artificial Analysis | AI and Software / Inference & GPU Infrastructure | AI and Software / Agents & Harness Engineering | jev | The content primarily analyzes model inference costs, prompt caching, and cost-aware model selection, which fit Inference & GPU Infrastructure's cost-optimization scope. Agents are the use case, so Agents & Harness Engineering is reasonable but less precise. |
| 155 | Mexico GP Driver Ratings | Lifestyle | News | candidate | The content analyzes a recent Formula 1 race, making News the closest available category for current-event sports coverage. Lifestyle does not reasonably describe driver ratings or race analysis. |
| 156 | Your AI Agents Shouldn't Care Where They Run - Nikhil Harithas, Factory | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | The content uses a coding agent as its case study, but its main subject is agent runtime and harness architecture: compute gateways, relays, identity, lifecycle management, and portable execution. B is more precise, though A remains reasonable because Droid is explicitly a coding agent. |
| 157 | Florida Learjet Crash - Second by Second 3D Replay with ATC audio \| God's Eye View | Visual Effects | News | candidate | The content primarily reports and reconstructs a recent real-world aviation disaster using flight data, ATC audio, and footage. Although it uses 3D visualization, it is not about visual-effects creation or technique. |
| 158 | How our agent skills research, build, and test a complete Elastic integration | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The content primarily demonstrates AI agents building and testing a software integration, making Coding Agents & Software Factories the more specific topic. Agents & Harness Engineering is also reasonable because the workflow uses coordinator and specialist-agent orchestration. |
| 159 | Debug a Slow Node.js App with OpenTelemetry, Elastic and AI | AI and Software / Software Engineering & DevOps | AI and Software / Evals & Observability | candidate | The content primarily demonstrates observability and tracing with OpenTelemetry and Elastic to diagnose application performance, making Evals & Observability the more specific fit. Software Engineering & DevOps is also reasonable because it covers Node.js debugging and performance optimization, but it is less precise. |
| 160 | I Don't Fear AI Slop. I Fear Untold Stories - Zack Proser, WorkOS | AI and Software / Automation & No-Code AI | AI and Software / AI News & Launches | jev | The content centers on an AI-powered Slack workflow that automates drafting and enables non-writers to create polished posts while retaining human review, which fits Automation & No-Code AI. It is not primarily reporting an industry announcement or launch, so AI News & Launches is a poor fit. |

## Every item

<details><summary>All 1000 items (Jev and Jina decision v1 (Jina API) labelings, verdict, latency)</summary>

| # | Title | Type | Jev | Jina decision v1 (Jina API) | Verdict | Jev ms | Jina decision v1 (Jina API) ms |
|---|---|---|---|---|---|---|---|
| 1 | Our Agents Shipped 6,000 PRs. Now They Build Features — Alex Lebedev, PostHog | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 368 | 154 |
| 2 | Introducing Lyria 4 in Google Flow Music | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 298 | 191 |
| 3 | A more helpful creative agent in Google Flow | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 266 | 122 |
| 4 | Fyre and Doomsday | video | History | Film and Video | jev | 161 | 147 |
| 5 | Look at Me. I Am The ISP Now | video | Gadgets and Technology | Gadgets and Technology | same | 214 | 184 |
| 6 | Who Actually Runs a D&D Game? | video | Tabletop RPG | Tabletop RPG | same | 130 | 237 |
| 7 | I Tested ChatGPT's Skydive. What You Need to Know. | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 140 | 183 |
| 8 | Mothership Has a Ship Problem | video | Tabletop RPG | Tabletop RPG | same | 139 | 198 |
| 9 | Ideogram 4.6 & Ming Image 0.2 in ComfyUI \| 13 Design Workflows (Ep47) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 178 | 241 |
| 10 | GitHub's #1 Trending Repo Just Changed How To Make 3D Models | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 157 | 200 |
| 11 | Set up an Amazon S3 dataset in Kibana, with no JSON and no Dev Tools | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 143 | 152 |
| 12 | Every Tudor Black Bay in One Room - A Guide to the Current Collection | video | Gadgets and Technology | Lifestyle | jev | 138 | 240 |
| 13 | Why The AI Your Company Gave You Feels So Bad. | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 125 | 175 |
| 14 | Warning: This Pull Request Contains Graphic Content — Stephen Chin & Cassandra Chin | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 195 | 218 |
| 15 | The Toll of E.P.A. Rollbacks in One Texas Town | podcast_episode | News | News | same | 155 | 170 |
| 16 | What xQc Gets Right About AI | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 216 | 153 |
| 17 | DeepSeek V4.1 Flash is INSANE, OpenAI Skydive Solved Computer Use, Kling 4.5 & Grok 4.8! A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 126 | 165 |
| 18 | GPT 6.3 Astra just mogged everyone | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 225 | 156 |
| 19 | Our Most Worn Watches of the Year for 2026 (Over 40 Creators Featured) | video | Lifestyle | Lifestyle | same | 131 | 149 |
| 20 | What's With All The Outages? | video | AI and Software / AI News & Launches | News | jev | 369 | 423 |
| 21 | Multiplayer Software Factories — Patrick Debois, Tessl | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 116 | 153 |
| 22 | OpenAI Just Dropped GPT-6.3 Astra Persistent Mode (What Each Level Unlocks) | video | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | 202 | 179 |
| 23 | I Cancelled Every Cloud Subscription | video | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | 130 | 154 |
| 24 | Watergate: Nixon Realises He is Completely Screwed | video | History | History | same | 286 | 201 |
| 25 | Did GPT 6.3 Astra just save OpenAI? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 433 | 196 |
| 26 | I'm Begging You to Start This AI Business in 2027 | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 264 | 210 |
| 27 | DLL Search Order Hijacking Explained with a Real Attack on Our EDR | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 272 | 461 |
| 28 | The Creepiest Phone Calls Ever Recorded | video | History | History | same | 260 | 191 |
| 29 | IN subqueries break out of the WHERE clause in ES\|QL | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | 300 | 211 |
| 30 | Anthropic Just Set a Trap for Claude | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 228 | 193 |
| 31 | Nanbeige4.3-3B vs MiniCPM5-15B-A2.5B: Why the Smaller Model Is Slower | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 274 | 201 |
| 32 | Do it All with Devin — Charlie Meyer & Giovanni D'Antonio, Cognition | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 328 | 159 |
| 33 | Our reaction to Fred Vasseur leaving Ferrari | podcast_episode | News | News | same | 266 | 193 |
| 34 | SaaS is officially dead...1 prompt to make your own app stack | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 224 | 179 |
| 35 | How a Tiny Chip Became America’s Biggest Weapon | podcast_episode | News | AI and Software / AI News & Launches | candidate | 186 | 316 |
| 36 | Ranking EVERY 2027 F1 circuit with Carlos Sainz | podcast_episode | Lifestyle | Film and Video | jev | 204 | 234 |
| 37 | Gemini 4 Krypton Will Be HUGE! GPT-6.5 Astra LEAKED?! Claude Opus Next & DeepSeek V5! AI N | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 295 | 201 |
| 38 | OK Go DEBUNK | video | Visual Effects | Visual Effects | same | 474 | 206 |
| 39 | Fitbit for watch collectors ⌚ | video | Gadgets and Technology | Gadgets and Technology | same | 219 | 208 |
| 40 | Dawn of War 4 Guide: Adeptus Mechanicus - Beginner Build Order & Basics | video | Science Fiction and Fantasy | Tabletop RPG | jev | 147 | 162 |
| 41 | Fitbit Air after 120 days: Done with watches! | video | Gadgets and Technology | Gadgets and Technology | same | 247 | 184 |
| 42 | Someone Built Claude Code, but for Hacking | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 278 | 168 |
| 43 | Answer the Call - Talking About PVP on Nyx 1 \| Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 236 | 204 |
| 44 | Nobody Knew Anthropic Was This Far Ahead | video | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | candidate | 260 | 218 |
| 45 | Agentic Code Review with Omnigent — Elise Gonzales & Bradford Chang, Databricks | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 205 | 193 |
| 46 | How FAST Can You Go Until You DIE? | video | Lifestyle | Visual Effects | jev | 208 | 208 |
| 47 | You Can't Vibe Code Your Business Rules Into Lean | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 162 | 172 |
| 48 | Costco Knows Something I Don't | video | Gadgets and Technology | Gadgets and Technology | same | 132 | 158 |
| 49 | People Aren't Buying Luxury Watches, Here's Why | video | Lifestyle | Lifestyle | same | 161 | 328 |
| 50 | 15 Mind Blowing Ways to Use Claude in 2027 | video | AI and Software / Coding Agents & Software Factories | AI and Software / Automation & No-Code AI | jev | 186 | 175 |
| 51 | Insane GitHub Repos You Need To Use Right Now | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 141 | 223 |
| 52 | Anthropic: "Your CLAUDE.md Is Making Claude Worse" | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 216 | 196 |
| 53 | Keep the Harness, Own Your Inference — Francisco Javier Arceo, Baseten | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 126 | 177 |
| 54 | HARU-122B - Same Voice AI, 30x Bigger Brain | video | AI and Software / Voice AI | AI and Software / Voice AI | same | 146 | 225 |
| 55 | 2026 Was the Year of … | podcast_episode | News | News | same | 181 | 185 |
| 56 | Google Just Solved the Biggest Problem With AI Images | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 266 | 187 |
| 57 | GPT-6.3 Astra vs Claude Fable 5.2: We Finally Have a New KING? (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 215 | 226 |
| 58 | GPT 6.3 Astra, HappyWan, Nano Banana 3, Vidu S3, ACE Music: AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 169 | 166 |
| 59 | AI Just Turned Learning Into a Video Game | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 153 | 3,663 |
| 60 | Every Type of Jacket Explained | video | Lifestyle | Lifestyle | same | 150 | 3,691 |
| 61 | Our Most Worn Watches of the Year for 2026 (Over 40 Creators Featured) | video | Lifestyle | Lifestyle | same | 207 | 288 |
| 62 | I Abruptly Stopped Drinking Caffeine And This Happened | video | Lifestyle | Lifestyle | same | 198 | 174 |
| 63 | What It Takes to Run a Company on Agent Swarms — Karan Vaidya, Composio | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 169 | 209 |
| 64 | I’ve Seen the Future and the Future is GOOD | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 144 | 178 |
| 65 | VFX Artists React to Bad & Great CGi 254 ft. Kane Parsons | video | Visual Effects | Visual Effects | same | 177 | 147 |
| 66 | 100x Engineer: The Claude Code Skill That Sounds Too Good to Be True | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 230 | 298 |
| 67 | 5 Controversial Things That Have Made My Life Better | video | Lifestyle | Lifestyle | same | 136 | 187 |
| 68 | Earning Autonomy: From Missions to Workstreams — Luke Alvoeiro, Factory | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 169 | 213 |
| 69 | Squadron 42 Skipped The Game Awards \| It Probably Shouldn't Have | video | Science Fiction and Fantasy | News | jev | 162 | 166 |
| 70 | Don't fly a Reclaimer solo until you watch this! Star Citizen | video | Science Fiction and Fantasy | Tabletop RPG | jev | 143 | 203 |
| 71 | Horu - This Space Empire Game Could Change Everything! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 325 | 211 |
| 72 | Sarah Huckabee Sanders Says MAGA Isn’t Dead | podcast_episode | News | News | same | 200 | 177 |
| 73 | Touring the Smart Homes of my Enemies + BIG NEWS | video | Gadgets and Technology | Gadgets and Technology | same | 163 | 158 |
| 74 | Why Random Numbers In Code Are Impossible | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 218 | 214 |
| 75 | Submit to Verification. | video | News | News | same | 120 | 198 |
| 76 | Nvidia's Driver Is Open Source Now (Sort Of) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 136 | 434 |
| 77 | I Tested GPT-6.3 Astra. What You Need to Know. | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 122 | 393 |
| 78 | 433 - Decagone (Preview) | podcast_episode | Tabletop RPG | Tabletop RPG | same | 151 | 161 |
| 79 | I tested Google's Gemini AI glasses. It got weird | video | Gadgets and Technology | Gadgets and Technology | same | 165 | 166 |
| 80 | I Went Viral for Driving Coast-to-Coast. This Is the Real Story Since | video | Lifestyle | Gadgets and Technology | jev | 148 | 394 |
| 81 | Star Citizen...A Game For 30+ Year Olds | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 129 | 329 |
| 82 | Elite Dangerous Is 12 Years Old and REFUSES to Die | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 148 | 298 |
| 83 | Introducing Point to Point \| Rivian | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 185 | 160 |
| 84 | OpenAI Is So Back | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 143 | 183 |
| 85 | GPT-6.3 Astra is on ANOTHER LEVEL! OpenAI's Best AI Model! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 167 | 176 |
| 86 | Forget AGI. You're Surrounded by Low-Hanging Fruit — Lucas Meijer | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 200 | 170 |
| 87 | I Became a Gunner for an Ace Pilot in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 139 | 153 |
| 88 | wtf is Unhobbling & why your agent harness is holding Claude back | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | 160 | 159 |
| 89 | Midjourney V9 Stuns, Nano Banana 3 & a FREE AI Video Fix! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 128 | 207 |
| 90 | The company that guards your secrets just lost its own... | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 806 | 196 |
| 91 | I Found the Cheapest RAM (It's a scam) | video | Gadgets and Technology | Gadgets and Technology | same | 142 | 160 |
| 92 | 3 Brand New Claude Features - Explore, Profiles, and Apps | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 156 | 153 |
| 93 | O Block, 5 Years Later | video | News | News | same | 140 | 149 |
| 94 | PromQL in Elasticsearch: Vector matching, label_replace, and 9 more functions | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 165 | 177 |
| 95 | Andor is the Star Wars campaign I’ve always wanted | video | Tabletop RPG | Tabletop RPG | same | 172 | 161 |
| 96 | Harvest now, decrypt never: Post-quantum TLS is on by default in Elasticsearch | article | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 142 | 147 |
| 97 | Is Motorola ACTUALLY Back? | video | Gadgets and Technology | Gadgets and Technology | same | 186 | 344 |
| 98 | This Tiny Line of Code Crashes Computers in Seconds | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 148 | 339 |
| 99 | Emberverse and the Pre-Technological Mind | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 154 | 151 |
| 100 | Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 153 | 169 |
| 101 | Laravel did what? | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 177 | 204 |
| 102 | The Chips at the Center of Everything | podcast_episode | News | Gadgets and Technology | jev | 152 | 206 |
| 103 | The Supreme Court Weighs In on Third-Country Deportations | podcast_episode | News | News | same | 124 | 239 |
| 104 | Claude Model 7 + Anthropic RSI, GPT-6.3 Astra TODAY! & Superintelligence by 2028! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 168 | 152 |
| 105 | Orca Bots: Always-On AI Bots on Your Own Machine | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 166 | 170 |
| 106 | Skaldova Season 2 - Ep. 9: The Night That Won't End | podcast_episode | Tabletop RPG | Tabletop RPG | same | 201 | 170 |
| 107 | Master 97% of Claude Duet in Under 23 Minutes | video | AI and Software / Automation & No-Code AI | AI and Software / Agents & Harness Engineering | jev | 131 | 149 |
| 108 | New FREE local "Nanobanana" is here. 4K + precise editing | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 151 | 152 |
| 109 | Nano Banana 3 Is Here, And It's a Beast! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 110 | 151 |
| 110 | What Your AI Doesn't Know: The Latest Trends in Agent Searches — Jeffrey Pinner, Exa | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 135 | 184 |
| 111 | This profession reveals a lot about the state of the galaxy... | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 153 | 147 |
| 112 | Watergate: The Most Unnecessary Break-in in Political History | video | History | History | same | 137 | 246 |
| 113 | Anthropic Engineer Just Released A New Way Of Using Claude Code | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 223 | 171 |
| 114 | My New TV is a SCAM | video | Gadgets and Technology | Gadgets and Technology | same | 128 | 629 |
| 115 | ComfyUI Load Image Explained: Mask Editor, Masks and Load Images from Folder | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 155 | 164 |
| 116 | Every Proof That Kills Encryption, Ranked | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 177 | 159 |
| 117 | How to Make AI Video Look Like a Real Movie (HappyWan Breakdown) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 167 | 162 |
| 118 | One ES\|QL command, zero reindexing: Vector search on data Elasticsearch never embedded | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 164 | 160 |
| 119 | Your Boss Wants An AI Swarm Because Anthropic Used 16 Agents To Build A Compiler. Now What | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 143 | 322 |
| 120 | Building a Safe Software Factory — Andrew Finch, Sonar | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 145 | 261 |
| 121 | From Schumer to A.O.C.: The Democrats’ Generational Shift | podcast_episode | News | News | same | 162 | 208 |
| 122 | GPT-6.3 Astra TODAY!?, Gemini 4 Gallium, DeepSeek V5 Incoming, & Claude Sonnet 5.6! AI NEW | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 140 | 233 |
| 123 | NASAs Insane Rules for Code That Can't Crash | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 293 | 159 |
| 124 | Reacting to our 2026 F1 Championship table predictions | podcast_episode | Lifestyle | News | jev | 174 | 157 |
| 125 | Delete Your Prompts | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 158 | 154 |
| 126 | Nice One, Microsoft | video | News | AI and Software / AI News & Launches | candidate | 128 | 159 |
| 127 | Why Every Influencer Is Suddenly Going Broke At The Same Time | video | News | News | same | 149 | 156 |
| 128 | Members Only Videos are a HUGE Problem on YouTube | video | Film and Video | AI and Software / AI News & Launches | jev | 141 | 166 |
| 129 | The 10 Most Embarrassing Open Issues on GitHub | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 169 | 200 |
| 130 | Claude just claimed 8 more unsolved Math problems... | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 149 | 162 |
| 131 | 🚨🚨 Building A Game That Is Out Of This World 🚨🚨 #ad | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 154 | 388 |
| 132 | I Tested Rivian’s New Self-Driving...Did They Finally Do It? | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 165 | 162 |
| 133 | Stop Rambling: The 3-2-1 Speaking Trick That Makes You Sound Like A CEO | video | Lifestyle | Lifestyle | same | 137 | 157 |
| 134 | I Tried Rivian's Point to Point Autonomy: Here's What Happened | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 134 | 171 |
| 135 | Rivian Gave me Access to Their Self Driving - It’s Impressive | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 166 | 164 |
| 136 | My First Rivian Point To Point Ride! Incredible Progress Shown On The Hardest Route I Coul | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 168 | 144 |
| 137 | all "Political Debate" content is just this... | video | Humor | Humor | same | 281 | 166 |
| 138 | AFK Engineering (Part 3): Gemini Audio & Live API — Thor Schaeff, Google DeepMind | video | AI and Software / Voice AI | AI and Software / Voice AI | same | 140 | 152 |
| 139 | Vietnam: How Nixon’s Dirty Tricks Sabotaged Peace in 1968 | video | History | History | same | 177 | 155 |
| 140 | AFK Engineering (Part 2): Gemini Managed Agents — Philipp Schmid, Google DeepMind | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | 134 | 161 |
| 141 | Claude Just Released the New Rules of How to Prompt it | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 176 | 178 |
| 142 | AI ruined google docs. I removed it. | video | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | 169 | 160 |
| 143 | Claude Fable 5.2 Changed Motion Graphics Forever | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 147 | 208 |
| 144 | Elasticsearch ES\|QL HIGHLIGHT: One query to mark them all | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 148 | 150 |
| 145 | AI Motion Graphics Showdown: Claude vs Gemini vs ChatGPT | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 164 | 155 |
| 146 | Fall of Atlantis - RPG Review | video | Tabletop RPG | Tabletop RPG | same | 156 | 149 |
| 147 | Google Just Turned Human Cells Into Tokens (CellGemma) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 304 | 287 |
| 148 | AFK Engineering (Part 1): From Terminal to Remote Agents — Ivan Leo, Google DeepMind | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 139 | 155 |
| 149 | Jess Lanzillo on D&D and White Wolf! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 141 | 152 |
| 150 | #271. Critical Role LIVE ACTION Movie! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 276 | 206 |
| 151 | Inside the Freakout Over Encryption | podcast_episode | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 159 | 196 |
| 152 | Claude Opera 5.6 LEAK? GPT-6.3 Astra Incoming, Nano Banana 3 & Gemini 4 Krypton! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 159 | 153 |
| 153 | AI Is Already Editing YouTube Videos | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 127 | 148 |
| 154 | Nano Banana 3 + Claude PRINTS the Most Beautiful Web Designs | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 157 | 150 |
| 155 | Music Assistant is WAY More Powerful Than I Thought! | video | AI and Software / Automation & No-Code AI | Gadgets and Technology | jev | 136 | 145 |
| 156 | I tested EVERY single IP KVM | video | Gadgets and Technology | Gadgets and Technology | same | 150 | 153 |
| 157 | One Switch To Rule Them All? TESmart 8K KVM Review (Long Term Test Review) | video | Gadgets and Technology | Gadgets and Technology | same | 182 | 151 |
| 158 | The Real Reason RAM Is So Expensive Right Now | video | Gadgets and Technology | Gadgets and Technology | same | 143 | 149 |
| 159 | Build Your Own Agent Harness with eve and Vercel — Owen Kephart, Vercel | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 137 | 162 |
| 160 | Giving My Kids the ONLY Affordable PC Upgrade | video | Gadgets and Technology | Gadgets and Technology | same | 134 | 142 |
| 161 | Here's why the OSR is unstoppable | video | Tabletop RPG | Tabletop RPG | same | 161 | 154 |
| 162 | Can you light a fire with moonlight? | video | Humor | Humor | same | 117 | 190 |
| 163 | The Mark of Caine | video | Film and Video | Film and Video | same | 162 | 153 |
| 164 | Is Your Fleet Ready for Ground Vehicle Play in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 153 | 151 |
| 165 | 2026 was freakin nuts for D&D | video | Tabletop RPG | Tabletop RPG | same | 156 | 176 |
| 166 | Bringing Nano Banana 3 to Google Flow | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 150 | 412 |
| 167 | Abu Dhabi GP Driver Ratings | podcast_episode | Lifestyle | News | candidate | 210 | 138 |
| 168 | This RPG Makes D&D's Magic Look Like Childs Play | video | Tabletop RPG | Tabletop RPG | same | 154 | 281 |
| 169 | 900 Free 3D Models in ComfyUI \| Turn Clay into Realistic Images (Ep46) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 213 | 177 |
| 170 | The 10 AI Skills That Will Create Millionaires in 2027 | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 155 | 172 |
| 171 | Teaching an agent to dream: The four memory APIs in Elastic Context Engine | article | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 121 | 152 |
| 172 | Elastic nightshift AI SRE: from alert to root cause and fix | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 148 | 143 |
| 173 | Who Survived the Great Dying – and Why | video | History | History | same | 129 | 159 |
| 174 | 7 AI Predictions For 2027 (And Why You Can Stop Chasing Every Release) | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 150 | 160 |
| 175 | Google's New Way Of Designing With AI Is Actually Insane | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 118 | 162 |
| 176 | Welcome to Age of Dragons! | video | Tabletop RPG | Tabletop RPG | same | 135 | 170 |
| 177 | I Tested IBM’s Free Docling V2 Models on 110 Pages | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 163 | 151 |
| 178 | The Rise of the Agent Workforce: Rethinking Agent Infrastructure — Ankit Mathur, Databrick | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 153 | 162 |
| 179 | A Rare Microsoft Win | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 154 | 210 |
| 180 | The Gen Z Car Hack: Buy in Texas, Pay $800 to Ship It, and Skip the Dealer Markup \| Networ | video | Lifestyle | Lifestyle | same | 141 | 197 |
| 181 | 10 Fitbit Air Features You NEED To Know! | video | Gadgets and Technology | Gadgets and Technology | same | 196 | 164 |
| 182 | iPhone Duo: After the Hype, Is It STILL Worth It? | video | Gadgets and Technology | Gadgets and Technology | same | 118 | 155 |
| 183 | Sold My 2022 Rivian R1T Quad to Carvana!! Best Truck Ever @Rivian #rivian #r1t | video | Gadgets and Technology | Gadgets and Technology | same | 189 | 425 |
| 184 | Divinity Is Trying To Top Baldurs Gate 3 - Luke Reacts | video | Tabletop RPG | Tabletop RPG | same | 186 | 185 |
| 185 | I Stopped Wearing The Apple Watch (Here's What Happened) | video | Gadgets and Technology | Gadgets and Technology | same | 132 | 152 |
| 186 | The Secret Money Behind Trump’s D.C. Makeover | podcast_episode | News | News | same | 162 | 166 |
| 187 | HappyWan: The Best AI Video Model Yet? 45 Seconds, Sound & Dialogue in ONE Generation! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 129 | 180 |
| 188 | Episode 46 \| Jenny White \| Strategic Account Director at Televerde | podcast_episode | Lifestyle | AI and Software / AI Strategy & Forward-Deployed | jev | 161 | 213 |
| 189 | Photo to Searchable Text in One Request: jina-ocr-v1 on Elastic | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 205 | 190 |
| 190 | They’re finally doing it | video | News | News | same | 182 | 242 |
| 191 | Blackwatch Command - Total War Meets Stellaris in Space! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 130 | 236 |
| 192 | I Asked Reddit What They Wanted to Know About Car Dealers | video | Lifestyle | Lifestyle | same | 186 | 226 |
| 193 | One Planet Cost Me 12 Ships \| Total War in Space Meets Empire at War \| Blackwatch Command  | video | Science Fiction and Fantasy | Tabletop RPG | jev | 145 | 181 |
| 194 | Why Battle For Middle Earth Is Better Than Ever In 2026 (Lord of the Rings RTS) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 141 | 243 |
| 195 | Doug DeMuro Thinks The Rivian R2 is the Best EV Ever? | video | Lifestyle | Lifestyle | same | 126 | 156 |
| 196 | 10 Incredible New RTS Mods You Need to Try! | video | Lifestyle | Tabletop RPG | jev | 145 | 375 |
| 197 | You're Not Behind: Why Everyone SEEMS To Have More Money Than You | video | Lifestyle | Lifestyle | same | 160 | 144 |
| 198 | Seth Green explains the hilarious "Mara Jade" George Lucas freak-out video! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 188 | 152 |
| 199 | PHP's biggest defender just rebuilt his life's work in Rust... | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 117 | 175 |
| 200 | I deleted 90% of my harness (And It Got Better) — Philipp Schmid, Google DeepMind | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 177 | 301 |
| 201 | HappyWan is 2.5x Cheaper Then Seedance 2.5 - Is It Better? | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 192 | 157 |
| 202 | Your Friend’s Parents Are Paying For Their Stuff | video | Lifestyle | Lifestyle | same | 142 | 165 |
| 203 | Car Dealerships Are Finally Facing the Consequences | video | News | News | same | 145 | 160 |
| 204 | How Elasticsearch ES\|QL queries files on S3 without indexing | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | 179 | 269 |
| 205 | Pomelli can now turn your photos and video clips into short promo videos. | article | AI and Software / Generative Media | AI and Software / AI News & Launches | candidate | 234 | 192 |
| 206 | The World's First 4K Monitor Was INSANE | video | Gadgets and Technology | Gadgets and Technology | same | 192 | 162 |
| 207 | The Darién Gap: The Deadliest Jungle On Earth | video | News | History | jev | 166 | 162 |
| 208 | The Wildest AI Film Trailer You'll See Today: Terminator Dragon (HappyWan) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 152 | 152 |
| 209 | A Comprehensive Guide to the Tudor Black Bay In Switzerland - Over 20 Watches Discussed | video | Lifestyle | Lifestyle | same | 152 | 192 |
| 210 | Define Kibana data views and Discover sessions as code, and ship them through CI/CD | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 204 | 177 |
| 211 | AI Filmmaker Explains: AI Video Is the Biggest Opportunity of 2027 | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 158 | 160 |
| 212 | One Rule, One Throwaway Skill: Agent Migrations with ast-grep — Justin Poehnelt, Helen’s F | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 136 | 170 |
| 213 | Star Citizen Still Sabotages Its Own Most Amazing Moments (Ft. For Science) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 155 | 169 |
| 214 | El Niño Is Here, and It’s Brutal | podcast_episode | News | News | same | 135 | 157 |
| 215 | GPT-6.3 Astra HUGE Leak, DeepSeek V5 Incoming, Gemini 4 Max & NEW Gemini Pixelbots! AI NEW | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 163 | 164 |
| 216 | Claude Code Can Now "Watch" Videos... But There's a Catch | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 137 | 181 |
| 217 | Is Motorola... Back? | video | Gadgets and Technology | Gadgets and Technology | same | 147 | 203 |
| 218 | Machine Trust — CJ Avilla, Anthropic | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 152 | 204 |
| 219 | Abu Dhabi GP Race Review | podcast_episode | News | News | same | 162 | 287 |
| 220 | Answer the Call - Talking Ground Vehicles in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 171 | 165 |
| 221 | How Nixon’s Paranoia Paved the Road to Watergate | video | History | History | same | 137 | 166 |
| 222 | I Invented an Instrument That PLAYS the WIND! | video | Gadgets and Technology | Gadgets and Technology | same | 177 | 167 |
| 223 | What really happens in a projector factory… | video | Gadgets and Technology | Gadgets and Technology | same | 134 | 177 |
| 224 | Leopold Aschenbrenner's 2027 Predictions Miss How Companies Actually Change. | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 156 | 360 |
| 225 | Tesla Owner Drives the 2027 BMW X5 - This Ruined Me | video | Lifestyle | Gadgets and Technology | candidate | 155 | 170 |
| 226 | Once in a Lifetime // Talking Heads // POMPLAMOOSE | video | Film and Video | Film and Video | same | 156 | 163 |
| 227 | How NPCs see players doing speedruns: | video | Humor | Humor | same | 161 | 168 |
| 228 | The Sunday Drive Ep. 1 - Rivian Autonomy and AI Day | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 254 | 175 |
| 229 | I Investigated The Weight Loss Drug Epidemic | video | Lifestyle | Lifestyle | same | 149 | 181 |
| 230 | This 22 MB AI Can See Everything! (Mirage) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 148 | 173 |
| 231 | Cursor Engineer's Fastest Growing Repo Is The Best Claude Code System | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 144 | 173 |
| 232 | This "wizard" thinks he ISN’T getting the death penalty. | video | Humor | Humor | same | 169 | 164 |
| 233 | RJ Scaringe: Self-Driving Cars, Next 10 years Changes EVERYTHING, Robots, AI impacts Socie | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 195 | 250 |
| 234 | How This Movie Erased Rome for 36 Years | video | Film and Video | Film and Video | same | 148 | 276 |
| 235 | RivianOS 2 \| Rivian | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 136 | 144 |
| 236 | Atlas VTT \| Free, Open-Source Virtual Tabletop Inside Obsidian (Open Beta Trailer) | video | Tabletop RPG | Tabletop RPG | same | 250 | 458 |
| 237 | Scaling charging for R2 and beyond \| Rivian Adventure Network | video | Gadgets and Technology | Gadgets and Technology | same | 214 | 440 |
| 238 | The Silmarillion in 30(ish) Minutes | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 184 | 194 |
| 239 | The 100-Year Plan to Transform Scotland | video | News | Lifestyle | jev | 146 | 173 |
| 240 | What HIMYM Understands About Being Lonely That Nobody Else Does | video | Film and Video | Film and Video | same | 125 | 160 |
| 241 | Could a Victorian Child Survive Taco Bell? | video | Humor | Humor | same | 141 | 287 |
| 242 | The Problem with the Naboo Starfighter in the Phantom Menace | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 192 | 154 |
| 243 | This is the actual SIZE of the BUILDING from FICTION! 😱🤯(3D Comparison) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 167 | 141 |
| 244 | Everything We Knew About T. Rex Is Wrong | video | History | History | same | 143 | 157 |
| 245 | Inference Engineering for Coding Agents — Philip Kiely, Baseten | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Coding Agents & Software Factories | jev | 187 | 186 |
| 246 | Unlimited SVG - OCR Learns to Draw | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 157 | 149 |
| 247 | Scalpers Are Finally Losing Everything | video | News | News | same | 149 | 158 |
| 248 | The End of the Cybertruck, a Culture War on Wheels | podcast_episode | News | Gadgets and Technology | jev | 177 | 369 |
| 249 | Gemini 4 Cobalt & Gluon, Claude Sonnet 5.6 Next Week, Anthropic Model 5 & Grok 4.8! AI NEW | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 193 | 156 |
| 250 | Dario is at it again... | video | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | candidate | 158 | 160 |
| 251 | Cryptography crisis, exotic spheres, Minimax M4, Qwen4 35B, Gemini 4 Live: AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 165 | 199 |
| 252 | Docker made a VM?? (Docker Sandboxes) | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 176 | 183 |
| 253 | The Empire Strikes Back Is NOT the Movie You Remember | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 183 | 286 |
| 254 | Things I Didn't Know About Money Until I Married a CFP | video | Lifestyle | Lifestyle | same | 149 | 175 |
| 255 | 61 Simple Things Everyone Should Have in Their Home | video | Lifestyle | Lifestyle | same | 270 | 207 |
| 256 | A Field Guide to Agent Shapes: From Long-Horizon to Open-Ended — Yacine Mahdid, Datadom | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 158 | 158 |
| 257 | This AI Operating System Is Smaller Than This Thumbnail (llm.asm) | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 160 | 158 |
| 258 | AI News: One of the Wildest Weeks of the Year | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 155 | 178 |
| 259 | Reaction to Abu Dhabi GP qualifying | podcast_episode | News | News | same | 194 | 156 |
| 260 | VFX Artists React to Bad & Great CGi 253 ft. Lorne Peterson | video | Visual Effects | Visual Effects | same | 155 | 159 |
| 261 | Your CPU has a COOLER BUILT IN | video | Gadgets and Technology | Gadgets and Technology | same | 218 | 385 |
| 262 | We Tested the 115" TV Built for Millionaires | video | Gadgets and Technology | Gadgets and Technology | same | 137 | 271 |
| 263 | Why the Palm Springs Housing Market Crashed | video | Lifestyle | Lifestyle | same | 210 | 164 |
| 264 | Under 40 Hours! Porsche Taycan Cannonball Run - Pushing For The NY To LA Electric Record | video | Lifestyle | Lifestyle | same | 240 | 162 |
| 265 | "Broke From Gooning!" Caleb Hammer Exposes The Purchases Destroying This Generation│Jack N | video | Lifestyle | Lifestyle | same | 221 | 222 |
| 266 | No Wonder He Played Villains So Well... | video | Film and Video | Film and Video | same | 168 | 152 |
| 267 | Jack Black Explains Why He Stormed Off The Set Of “Tropic Thunder” \| Conan O'Brien Needs A | video | Humor | Humor | same | 143 | 168 |
| 268 | SpaceX Engineer Explains: The New Rules of Building With AI | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 206 | 160 |
| 269 | The Rivian R2 After 5000 Miles - A Frustratingly Good Car | video | Gadgets and Technology | Gadgets and Technology | same | 171 | 160 |
| 270 | MKBHD Reviews My Cars \| Garage Reveal | video | Lifestyle | Lifestyle | same | 233 | 178 |
| 271 | Why Ramsey Would NEVER Hire Caleb Hammer \| George Kamel | video | Lifestyle | Lifestyle | same | 131 | 260 |
| 272 | Judgement Is the Last Job — Ishaan Dey, Google DeepMind | video | AI and Software / Agents & Harness Engineering | AI and Software / AI Strategy & Forward-Deployed | candidate | 173 | 183 |
| 273 | Star Citizen is Finally Introducing a "Long Lost" Feature From 8 Years Ago | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 193 | 203 |
| 274 | I Just Bought 10,000 Shares of Rivian. Here’s Why I’m Not THAT Crazy | video | Lifestyle | Lifestyle | same | 153 | 157 |
| 275 | Ladybird Is Here... And It's Not Another Chrome Clone | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 171 | 178 |
| 276 | The 2 GREATEST D&D Adventures From EVERY Edition! | video | Tabletop RPG | Tabletop RPG | same | 230 | 271 |
| 277 | Overloaded by Slop \|\| CheckPoint 656 | video | News | News | same | 131 | 216 |
| 278 | Plug-in Solar Is Insane. | video | Gadgets and Technology | Gadgets and Technology | same | 188 | 187 |
| 279 | Anvil Liberator Review \| Star Citizen 4.10 4K Gameplay | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 158 | 217 |
| 280 | I Rewatched Disney’s Star Wars It’s Worse Than You Remember | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 135 | 157 |
| 281 | I hacked Alexa!!! NO MORE ADs | video | AI and Software / Automation & No-Code AI | Gadgets and Technology | jev | 169 | 235 |
| 282 | Jesse Eisenberg Is Trying to Be Good, but Fame Keeps Getting in the Way | podcast_episode | Lifestyle | Film and Video | jev | 181 | 378 |
| 283 | MiniMax M4 is INSANE! Powerful, Fast & Cheap! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 162 | 428 |
| 284 | VFX Artists React to Bad & Great CGi 253 ft. Lorne Peterson [EXTENDED] | video | Visual Effects | Visual Effects | same | 149 | 378 |
| 285 | Uh... Is Encryption Broken Now? | video | News | AI and Software / Security & AI Safety | candidate | 152 | 158 |
| 286 | UPDATED: The New Job of the Data Team Is Providing Context to AI — George Fraser, Fivetran | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 174 | 182 |
| 287 | AI Agents Are Reverse-Engineering Apps. This Tool Fights Back (BLA) | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 165 | 192 |
| 288 | 432 - World of Warcraft Gameplay Expansion | podcast_episode | Tabletop RPG | Tabletop RPG | same | 146 | 196 |
| 289 | The Future of Bounty Hunting in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 263 | 166 |
| 290 | Stop Prompting, Start Delegating — Ross Cefalu & Dex Horthy, Factory | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 147 | 285 |
| 291 | SaltEMike Reacts to Star Citizen \| Behind the Ships: Ground Vehicles in Alpha 5.0 | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 150 | 153 |
| 292 | Purging The Witch Wood of Godless Horrors \| BODYCAM | video | Science Fiction and Fantasy | Tabletop RPG | jev | 177 | 159 |
| 293 | This Is The Only Claude Code Tutorial You Ever Need | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 165 | 152 |
| 294 | Reaction to Abu Dhabi GP practice | podcast_episode | News | News | same | 147 | 172 |
| 295 | I tried Amazon's new open-weight model... can it beat China? | video | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | 143 | 353 |
| 296 | Claude + Blender Got Even Better for Making AI Videos (NEW Method) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 166 | 159 |
| 297 | Portal 2's Source Code Leaked (and it's hilarious) | video | Humor | AI and Software / Software Engineering & DevOps | jev | 136 | 179 |
| 298 | The Star Wars RPG That Helped Build the Galaxy Is Back — for Free | video | Tabletop RPG | Tabletop RPG | same | 136 | 150 |
| 299 | These FREE AI Tools are INSANE \| FREE & LOCAL #1 | video | AI and Software / Generative Media | AI and Software / AI News & Launches | jev | 142 | 155 |
| 300 | Enhance in Kibana: Review and restyle an existing dashboard with one click | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 148 | 280 |
| 301 | Musings about the Muse Charm | video | Gadgets and Technology | Gadgets and Technology | same | 235 | 163 |
| 302 | Could AI Actually Wipe Out Humanity? Here's Why I Don't Think So. | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 145 | 153 |
| 303 | Fighting Slop — Ankit Jain, Aviator | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 150 | 159 |
| 304 | A Look Back on The Force Awakens | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 160 | 156 |
| 305 | Google stop banning People | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 156 | 158 |
| 306 | SambaNova - Optimizing Your Latency Budget | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 175 | 161 |
| 307 | 39 Essential Claude Code Tricks in Just 17 Minutes | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 157 | 194 |
| 308 | Can A.I. Help You Get a Second Date? | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 162 | 169 |
| 309 | The Public Interrogation of Jensen Huang | podcast_episode | News | News | same | 128 | 189 |
| 310 | Qwen 4 35B IS THE BEST Local AI Model Yet! Basically Opus Locally! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 180 | 205 |
| 311 | What the Hell Is Going On With Tech? | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 156 | 281 |
| 312 | Skaldova Season 2 - Ep. 8: The Neverending Fey Yonder | podcast_episode | Tabletop RPG | Tabletop RPG | same | 136 | 596 |
| 313 | Everything You Need to Know About the “Emergency” AI Situation | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 161 | 149 |
| 314 | Should This Merge? — Itamar Friedman, Qodo | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 167 | 142 |
| 315 | Writing Just One Function In Rust (Huge Performance Gains) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 144 | 176 |
| 316 | The latest AI news we announced in November 2026 | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 192 | 163 |
| 317 | The Strange History of the Dodo | video | History | History | same | 154 | 218 |
| 318 | Try Pillowfort, an experimental game creation tool built with game creators | article | AI and Software / Software Engineering & DevOps | AI and Software / AI News & Launches | jev | 142 | 142 |
| 319 | Who Tries to SKIP a Free $5000 Upgrade?? - AMD $5000 Ultimate Tech Upgrade | video | Gadgets and Technology | Gadgets and Technology | same | 135 | 189 |
| 320 | Gods Don't Give Gifts - Official Trailer 2 (2026) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 193 | 160 |
| 321 | ComfyUI Save Image Explained: Preview Image, Output Folder and Metadata | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 212 | 208 |
| 322 | Ctrl + Z comes to Kibana dashboards: 100 steps of undo, plus multilayer ES\|QL charts | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 170 | 188 |
| 323 | I Built a Fully Local JARVIS That Runs My Software Factory (Here's How) | video | AI and Software / Voice AI | AI and Software / Coding Agents & Software Factories | jev | 210 | 151 |
| 324 | 8 Tech Giants Say Change Encryption ASAP | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 142 | 144 |
| 325 | AI Just Changed the Rules of the Internet. | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 233 | 146 |
| 326 | What Will You Build When AI Is 10x Faster? — Natalie Serrino, Gimlet Labs | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 163 | 145 |
| 327 | Build a Coding Agent Harness From an Empty Loop — Tejas Kumar, IBM | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | 129 | 155 |
| 328 | The Woman at the Center of the Nvidia Spy Saga | podcast_episode | News | News | same | 151 | 151 |
| 329 | NixOS 26.11 released | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 174 | 148 |
| 330 | Gemini 5 Preview HUGE Leak, MiniMax M4, NEW Claude Opus & Sonnet Next Checkpoint! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 143 | 151 |
| 331 | Quantum Safe Encryption Is Accidentally Breaking Government Censors | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 162 | 159 |
| 332 | Oh he admitted it | video | News | News | same | 344 | 161 |
| 333 | From Filesystems to Databases — Joe Zein, Soal Labs | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 166 | 145 |
| 334 | The App Era Is Ending. Even Salesforce Says You Might Never Need To Log In Again. | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 141 | 181 |
| 335 | ByteDance Drops Seedance VR & a Vision Pro Killer! | video | Gadgets and Technology | Gadgets and Technology | same | 161 | 167 |
| 336 | Closing the Agentic Loop — Kent C. Dodds | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 151 | 148 |
| 337 | Did AI just crack the 49 year old math that secures the internet? | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 162 | 214 |
| 338 | M-M-Max Headroom Showed Us The Future | podcast_episode | Film and Video | Film and Video | same | 170 | 311 |
| 339 | Can an 0.08$/sec AI Video Generator Beat Seedance 2.5? | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 177 | 160 |
| 340 | Encore Episode: What Warren Buffett Understood About Capitalism | podcast_episode | News | News | same | 221 | 192 |
| 341 | Why NO ONE Will Sell You the Best Thermal Paste | video | Gadgets and Technology | Gadgets and Technology | same | 177 | 202 |
| 342 | Secretly Filming U.S. Marine War Crimes | video | Film and Video | Film and Video | same | 118 | 139 |
| 343 | Star Wars: Starfighter \| Another Symptom of Disney's Bigger Problem | video | Film and Video | Film and Video | same | 145 | 196 |
| 344 | From 52k to 112k log lines/s: 3 settings and logsdb_columnar in Elasticsearch | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 178 | 290 |
| 345 | Stripe’s Head Of Design Just Revealed A Fix To AI Design | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 144 | 350 |
| 346 | The Anthropic Situation | video | AI and Software / Models, Training & Research | AI and Software / Security & AI Safety | candidate | 135 | 170 |
| 347 | Unfortunately, Never Hitting Your Claude Limit is Too Easy | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 134 | 364 |
| 348 | Your Automation Is Overthinking It — Chibi Vikram & Kevin Bernstein, UiPath | video | AI and Software / Agents & Harness Engineering | AI and Software / Automation & No-Code AI | candidate | 242 | 145 |
| 349 | Nemotron-Labs-Image-30B-A3B - Autoregressive Images | video | AI and Software / Models, Training & Research | AI and Software / Generative Media | jev | 152 | 163 |
| 350 | Forgotten Realms’ Guide to the Dalelands and Mythmakers! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 147 | 283 |
| 351 | #270. Get Your DM to Approve ANY D&D Class \| Eldritch Lorecast | podcast_episode | Tabletop RPG | Tabletop RPG | same | 122 | 242 |
| 352 | Life Inside Russia and Ukraine’s ‘Kill Zone’ | podcast_episode | News | News | same | 185 | 215 |
| 353 | 8 NEW Gemini Models Incoming, Amazon Ergo is INSANE, Claude Sonnet 5.6 & OpenAI in Trouble | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 142 | 162 |
| 354 | I didn't expect this from Amazon | video | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | 144 | 222 |
| 355 | Our 2026 Abu Dhabi GP predictions | podcast_episode | Lifestyle | Lifestyle | same | 223 | 157 |
| 356 | New AI breakthrough changes everything (Plato’s Key) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 220 | 157 |
| 357 | 431 - Hope Dies Last with Mike Underwood | podcast_episode | Tabletop RPG | Tabletop RPG | same | 148 | 164 |
| 358 | Laravel Rust Has Landed And It's Fast (Explained in 5 minutes) | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 143 | 202 |
| 359 | ByteDance Drops Seed Audio 1.5 & Seedance 3.0 Leaks Are Wild! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 161 | 153 |
| 360 | Anthropic just cracked Internet Encryption | video | AI and Software / Security & AI Safety | AI and Software / AI News & Launches | jev | 141 | 170 |
| 361 | Building World-Class GTM into an Agent — Mihail Eric, Monaco | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 147 | 152 |
| 362 | Squadron 42 Gameplay Follow-Up Q&A Session | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 159 | 176 |
| 363 | Hubworld: Aidalon is everything I wanted Netrunner to be | video | Tabletop RPG | Tabletop RPG | same | 160 | 214 |
| 364 | The Worst Launch I’ve Ever Seen - GoogleBook | video | Gadgets and Technology | Gadgets and Technology | same | 272 | 164 |
| 365 | 🚨🚨 ADVENT OF CODE 🚨🚨 | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 149 | 262 |
| 366 | Qatar GP Driver Ratings | podcast_episode | Lifestyle | Film and Video | jev | 129 | 166 |
| 367 | I’m Really Mad About Twilight Sword | video | Tabletop RPG | Tabletop RPG | same | 149 | 204 |
| 368 | How to Upscale AI Videos in ComfyUI \| RelayVSR 2x & 4x (Ep45) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 181 | 149 |
| 369 | Who's asking? Per-user Elasticsearch access for Amazon Bedrock AgentCore agents | article | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 228 | 203 |
| 370 | Someone Broke In Overnight. Let’s Find Out Who — DAY 1 TryHackMe 2026 | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 138 | 213 |
| 371 | That Time Almost Everything Died | video | History | History | same | 161 | 160 |
| 372 | I'm Seeing 10 Job Changes Inside Companies That Layoff Headlines Don't Show. | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 157 | 162 |
| 373 | The New Job of the Data Team Is Providing Context to AI — George Fraser, Fivetran | video | AI and Software / Memory & Context Engineering | AI and Software / AI Strategy & Forward-Deployed | candidate | 178 | 152 |
| 374 | Higgsfield Co-Founder: Anyone Can Make Money With AI Video | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 126 | 142 |
| 375 | Quinns Quest Reviews: Doomsong & Outcast Silver Raiders | video | Tabletop RPG | Tabletop RPG | same | 158 | 146 |
| 376 | Caveling-2-Mini: Half the Inkling Thinking, Twice as Fast | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 126 | 176 |
| 377 | Abdul El-Sayed on Shaking Up Washington, and His Own Party | podcast_episode | News | News | same | 155 | 142 |
| 378 | Better Stack launches Cloud | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 156 | 154 |
| 379 | Claude 6 DELAYED?! Qwen 4 35B, Grok 4.8 Preview, Google’s AI Takeover & Opus 5.6 Nerf! AI  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 209 | 147 |
| 380 | AI Didn't Break Encryption. Here's What It Did | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 138 | 151 |
| 381 | Is it finally over? | video | News | Gadgets and Technology | candidate | 165 | 161 |
| 382 | Don't Buy a Skylight Calendar. Build This. | video | Gadgets and Technology | Gadgets and Technology | same | 211 | 334 |
| 383 | The “Little Weirdos” We Found In The Mariana Trench | video | News | News | same | 142 | 299 |
| 384 | The biggest launch in gaming history has one major flaw... | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 168 | 142 |
| 385 | Scaling Enterprise AI: Platform Challenges Beyond MCP — Utkarsh Shrivastava, Netflix | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 186 | 165 |
| 386 | 8 PC Upgrades That Are Still Cheap | video | Gadgets and Technology | Gadgets and Technology | same | 136 | 139 |
| 387 | The Most Winning Trees in the World | video | Lifestyle | Lifestyle | same | 157 | 148 |
| 388 | How Humans Caused the Mammoths to Go Extinct | video | History | History | same | 170 | 297 |
| 389 | 430 - Exploring the World of Warcraft (Preview) | podcast_episode | Science Fiction and Fantasy | Tabletop RPG | candidate | 224 | 152 |
| 390 | This Browser Tab Is Running a Real Linux Kernel (unkernel) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 142 | 157 |
| 391 | These 8 New Features Completely Change How You Use Claude | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 157 | 143 |
| 392 | Anthropic Just Delayed the Next Claude | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 136 | 160 |
| 393 | Why your agent forgets: The 5 jobs a memory system has to do before it’s worth building on | article | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 134 | 176 |
| 394 | The Zen Master of Python | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 144 | 154 |
| 395 | What If You Cut A Deep Sea Internet Cable? | video | Gadgets and Technology | Gadgets and Technology | same | 151 | 162 |
| 396 | Proactive Agent Engineering — Sydney Runkle, LangChain | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 207 | 282 |
| 397 | Why A.I. Is Pitting Schools Against Google | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 162 | 156 |
| 398 | Google Just Fixed AI-Written Frontend Code (Modern Web Guidance) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 159 | 154 |
| 399 | Gemini 4 Helium, Google RSI CONFIRMED, Claude Opus & Haiku 5.6, Grok 5, Step 5! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 175 | 330 |
| 400 | Pilots Landing During LAX Earthquakes - 3D Replay in God's Eye View | video | News | AI and Software / Generative Media | jev | 302 | 210 |
| 401 | The Claude sabotage drama is getting weird | video | AI and Software / Evals & Observability | AI and Software / Security & AI Safety | jev | 314 | 156 |
| 402 | Qatar GP Race Review | podcast_episode | News | News | same | 270 | 227 |
| 403 | The True Cost of AI Coding — Scott Tolinski, Syntax | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 234 | 232 |
| 404 | Answer the Call - Talking Professions in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 210 | 158 |
| 405 | The Nazis Thought They Were the Good Guys | video | History | History | same | 231 | 189 |
| 406 | I am One Failure Away From Data Loss | video | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | 129 | 213 |
| 407 | Stop Hitting Try Again on Weird AI Answers (Do This Instead) | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 173 | 146 |
| 408 | How I Use Seedance 2.5 & Claude Fable 5.2 For AI Filmmaking | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 163 | 142 |
| 409 | I Gave Claude 100 Real Freelance Jobs (It Hit a Wall) | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 158 | 167 |
| 410 | Anthropic Just Revealed Your Biggest Claude Code Workflow Mistake | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 181 | 152 |
| 411 | Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 188 | 161 |
| 412 | SenseNova Loop-9B: The In-Between Looped Model | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 148 | 175 |
| 413 | ‘Modern Love’: Isabel Allende and Her Mother Told Each Other (Almost) Everything | podcast_episode | Lifestyle | Lifestyle | same | 112 | 249 |
| 414 | Bonsai 2.5 27B IS INSANE! Opus Level BUT ONLY 6GB & That Runs on ONE GPU! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 163 | 184 |
| 415 | Quantum gravity, GTA 6 cracked, VP vs VNP, Claude gets dumb, GLM 5.4: AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 183 | 285 |
| 416 | Your Local AI Gets Smarter While It Dreams (Using songe) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 130 | 148 |
| 417 | Reaction to Qatar GP qualifying | podcast_episode | News | News | same | 170 | 148 |
| 418 | Autocomplete for Actions: System One from the UI to the DB — Scott Roberts, Workday | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 174 | 163 |
| 419 | How H. P. Lovecraft’s Toxic Ideas Still Infest Modern Sci-Fi | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 138 | 169 |
| 420 | SaltEMike Reacts to The Community's Reaction to Player Trading Hubs...It's BAD... | video | Science Fiction and Fantasy | Tabletop RPG | jev | 219 | 152 |
| 421 | Directors React to Bad & Great CGi #2 (ft. Brad Bird) | video | Visual Effects | Visual Effects | same | 229 | 159 |
| 422 | The CHEAPEST GTA 6 Gaming Setup | video | Gadgets and Technology | Gadgets and Technology | same | 176 | 145 |
| 423 | I Tried to Make Claude Go Rogue 100 Times | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 165 | 150 |
| 424 | HARU-4B The Mini Bidirectional Voice Model | video | AI and Software / Voice AI | AI and Software / Voice AI | same | 189 | 159 |
| 425 | Your LLM Judge Is Hallucinating Too — Brian Kennedy, ZoomInfo | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 150 | 148 |
| 426 | 94% Fewer Tokens? I Tested Gortex With Claude Code | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Coding Agents & Software Factories | candidate | 142 | 183 |
| 427 | This is Ridiculous | video | Gadgets and Technology | Gadgets and Technology | same | 165 | 147 |
| 428 | Pedro Pascal’s Life Began With a Rupture. He’s Still Coming to Terms With It. | podcast_episode | Lifestyle | Film and Video | jev | 192 | 160 |
| 429 | How Netflix Cut Crashes To Almost Zero (Temporal) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 168 | 157 |
| 430 | Claude Sonnet 6 Is Going To Be INSANE! AI Singularity, Grok 4.8, HUGE Gemini Updates & MOR | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 145 | 156 |
| 431 | Agh, Google Made It Worse! | video | News | News | same | 162 | 201 |
| 432 | you need to try Nod RIGHT NOW!! (n8n's open-source AI agent) | video | AI and Software / Security & AI Safety | AI and Software / Agents & Harness Engineering | jev | 153 | 147 |
| 433 | The Best TV to Buy This Black Friday: TCL QM7L Pro | video | Gadgets and Technology | Gadgets and Technology | same | 139 | 170 |
| 434 | Reaction to Qatar GP practice | podcast_episode | News | News | same | 156 | 153 |
| 435 | The Most Reckless Bounty Hunter in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 159 | 166 |
| 436 | Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 135 | 151 |
| 437 | Paradropping Into a Nightmare \| Arma 3 | video | History | Film and Video | tie | 170 | 165 |
| 438 | How to Make Pro-Level AI Animation (Complete Guide) | video | Visual Effects | Visual Effects | same | 156 | 150 |
| 439 | SaltEMike Reacts to Star Citizen \| 10 From the Community: Professional Pursuits | video | Science Fiction and Fantasy | Tabletop RPG | jev | 145 | 159 |
| 440 | Welcome to MKBHQ! The Ultimate Video Studio Tour | video | Film and Video | Film and Video | same | 127 | 178 |
| 441 | You Were Right About my Braces | video | Lifestyle | Lifestyle | same | 155 | 194 |
| 442 | Your p95 hides 95% of requests; ES\|QL histogram charts don't | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 148 | 150 |
| 443 | I just upgraded my free AI VFX PIPELINE | video | Visual Effects | Visual Effects | same | 136 | 155 |
| 444 | MÖRK BORG Meets Shadowdark. Is This Actually a Good Idea? | video | Tabletop RPG | Tabletop RPG | same | 150 | 183 |
| 445 | The wild world of tech in 2027... | video | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | candidate | 146 | 360 |
| 446 | Is AI Just Making You Faster At A Job You Never Wanted? 4 Steps To Find A Better Use For I | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 147 | 176 |
| 447 | Tech We're Thankful For | video | Gadgets and Technology | Gadgets and Technology | same | 120 | 146 |
| 448 | 3 Ways To Actually Build Insanely Beautiful Websites With Codex | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 152 | 135 |
| 449 | Skyrim : Blood Makes the Grass Grow | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 270 | 275 |
| 450 | Why Cloudflare Became a Neolab — Michelle Chen, Cloudflare | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 154 | 160 |
| 451 | I Grew a Faceless Instagram With Claude (Real Results) | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 126 | 139 |
| 452 | Inkling 2 Mini - The Qwen 27B Killer? | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 153 | 139 |
| 453 | I’m impressed OpenAI | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 159 | 163 |
| 454 | Directors React to Bad & Great CGi #2 (ft. Brad Bird) [EXTENDED CUT] | video | Film and Video | Film and Video | same | 152 | 144 |
| 455 | From Wirecutter: Don’t let Inflated Prices Ruin your Black Friday | podcast_episode | Lifestyle | Gadgets and Technology | jev | 138 | 137 |
| 456 | How A.I. Is Transforming Mathematics | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 246 | 161 |
| 457 | It's Happening... AI Could Break the Internet as We Know It | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 150 | 149 |
| 458 | Continual recursive self improvement is here! | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 312 | 160 |
| 459 | Unlikely Allies | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 159 | 145 |
| 460 | you need to self-host Github RIGHT NOW!! | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 231 | 151 |
| 461 | Space DOJO | video | Humor | Humor | same | 215 | 174 |
| 462 | Execution Is Free. How Ambitious Are You? — Jason Liu, OpenAI | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 140 | 147 |
| 463 | COOL 5.0 Liberator & Galaxy Updates! + Arcade Machines On Ships?? \| 5.0 PTU | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 155 | 153 |
| 464 | This Might Be The Coolest Feature in Alpha 5.0 PTU (Currently Disabled) | video | Science Fiction and Fantasy | Gadgets and Technology | jev | 136 | 168 |
| 465 | Which Tech Youtuber can build the Best $1000 Gaming PC | video | Gadgets and Technology | Gadgets and Technology | same | 168 | 158 |
| 466 | You Are Not Alone - Episode 1 | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 123 | 164 |
| 467 | The Voyage That Drove Captain Cook to Madness | video | History | History | same | 160 | 281 |
| 468 | Query a million trades in natural language with AWS Quick and Elastic Agent Builder MCP se | article | AI and Software / MCP & Agent Interop | AI and Software / MCP & Agent Interop | same | 150 | 163 |
| 469 | ComfyUI VAE Explained: Load VAE, VAE Decode and VAE Encode | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 240 | 150 |
| 470 | The Fatal Weakness that Controlled the Galactic Empire | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 137 | 156 |
| 471 | Stop Building Software Factories — Justin McCarthy, Diffusion | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 135 | 148 |
| 472 | This Tool Checks If Your AI-Written Rust Actually Works | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 169 | 144 |
| 473 | Don’t Let Go: My Balloon Training for the Macy’s Thanksgiving Day Parade | podcast_episode | Lifestyle | Film and Video | jev | 186 | 211 |
| 474 | You Are Not Alone - Final Trailer | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 164 | 179 |
| 475 | Claude 6.0 LEAKED?! AI Quantum Scares, HUGE Gemini Breakthrough, Gemini Bots & MORE! AI NE | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 180 | 182 |
| 476 | It’s happening, Rockstar | video | News | News | same | 191 | 154 |
| 477 | 1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 175 | 186 |
| 478 | RANKING the BEST AI Models for Coding \| TIER LIST | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 155 | 168 |
| 479 | I Tested 9 Ways to Use Claude Code for Free (3 are worth it) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 142 | 160 |
| 480 | 15 Cool Cars for Cool Guys (in 2027) | video | Lifestyle | Lifestyle | same | 235 | 148 |
| 481 | I've Been Keeping This A Secret | video | Film and Video | Film and Video | same | 129 | 142 |
| 482 | Math's million dollar problem is solved... and nobody knows how | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 132 | 182 |
| 483 | Migrating our Messages API to Rust | article | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 144 | 415 |
| 484 | I’m Sorry for Making This - Game Mashups Explained | video | AI and Software / Generative Media | AI and Software / AI News & Launches | jev | 195 | 140 |
| 485 | Our 2026 Qatar GP predictions | podcast_episode | Lifestyle | Film and Video | jev | 138 | 170 |
| 486 | This Claude Code Feature Is Broken... Vercel Just Fixed It | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 150 | 356 |
| 487 | Eating Home Alone | video | Humor | Humor | same | 244 | 153 |
| 488 | Nvidia Took Jensen Back. Don't Expect Cheaper Laptops In 2027. | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 168 | 158 |
| 489 | 2 lines, 1 document: Pairing Elasticsearch bulk actions in Logstash | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 155 | 139 |
| 490 | you need to self-host Google Photos RIGHT NOW!! | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 362 | 150 |
| 491 | How 21 People Built a $100M+ Agent Company — Quinn Slack, Amp | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 194 | 140 |
| 492 | 10 Years of RPG YouTube | video | Tabletop RPG | Tabletop RPG | same | 263 | 148 |
| 493 | Best of Daggerheart: The Sablewood Messengers! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 150 | 139 |
| 494 | #269. Is XP Leveling DEAD in D&D? \| Eldritch Lorecast | podcast_episode | Tabletop RPG | Tabletop RPG | same | 175 | 156 |
| 495 | Democrats’ New Climate Strategy? Deregulation. | podcast_episode | News | News | same | 182 | 274 |
| 496 | Claude Opus 5.6 (Next) Will Be the GREATEST AI Model EVER! & AI Models Are TOO POWERFUL to | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 167 | 150 |
| 497 | We Got GTA6 Before the End of the World | video | Humor | Humor | same | 241 | 154 |
| 498 | Claude Artifacts Just Got a Huge Upgrade | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 190 | 152 |
| 499 | Palmer Luckey on War 2.0 | video | News | News | same | 190 | 138 |
| 500 | Here’s How to Cut Your Seedance 2.5 Costs in Half | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 165 | 147 |
| 501 | How to Ship Millions of Lines of Agent-Written Code — Jarred Sumner, Anthropic | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 129 | 154 |
| 502 | Today I'm spilling the beans... | video | Tabletop RPG | Tabletop RPG | same | 150 | 151 |
| 503 | No AI Slop Manifesto | video | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | 235 | 157 |
| 504 | Which D&D Books Should You BUY? (2026) | video | Tabletop RPG | Tabletop RPG | same | 140 | 151 |
| 505 | How to Make Seamless Patterns in ComfyUI \| Fabric, Wallpaper & Games (Ep44) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 170 | 177 |
| 506 | Obojima is D&D Meets Studio Ghibli | video | Tabletop RPG | Tabletop RPG | same | 190 | 144 |
| 507 | Las Vegas GP Driver Ratings | podcast_episode | Lifestyle | Film and Video | jev | 164 | 140 |
| 508 | Software Factories: Escape from Trash Mountain — Steve Yegge, Gas Town | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 164 | 145 |
| 509 | Claude Code Just Silently Released a Cheaper Mode | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 191 | 144 |
| 510 | ZGX Fury - Train Your Own AI No Cloud Needed | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 116 | 144 |
| 511 | Independent filmmakers in India bring big-screen stories to life with Google Flow. | article | Film and Video | AI and Software / Generative Media | candidate | 112 | 202 |
| 512 | Too Big to Fire: Jensen Huang’s Return to Nvidia | podcast_episode | News | News | same | 117 | 135 |
| 513 | Claude Opus 5.6 Early Preview! Gemini 4 Helium, GLM-5.4, Quantum AI & Superintelligence! A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 134 | 142 |
| 514 | Anthropic JUST Solved Mathematics… Now what? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 157 | 152 |
| 515 | Yaaay Number Go Back Up | video | News | News | same | 154 | 202 |
| 516 | Trump's Mission to Get Jensen Huang Back at Nvidia | podcast_episode | News | News | same | 139 | 143 |
| 517 | Forget JARVIS... I Built HAL9001 (It’s Still Insane) | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 143 | 156 |
| 518 | I'm Starting Over | video | Film and Video | Film and Video | same | 157 | 331 |
| 519 | Jensen is back | video | News | AI and Software / AI News & Launches | candidate | 190 | 144 |
| 520 | 12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 154 | 148 |
| 521 | Google's mid-tier model just beat its own flagship... | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 155 | 148 |
| 522 | Your Components Are Agent Tools Now (UI SDK) | video | AI and Software / MCP & Agent Interop | AI and Software / MCP & Agent Interop | same | 150 | 356 |
| 523 | Captain Cook: How a Yorkshire Farm Boy Conquered the World’s Oceans | video | History | History | same | 140 | 148 |
| 524 | Mac Gaming is Solved But Not By Apple | video | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | 133 | 152 |
| 525 | Harness Adapters - Fit Your Model to Your Harness | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 164 | 153 |
| 526 | This Is How You Actually Make Insane Claude Motion Graphics | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 158 | 152 |
| 527 | Elasticsearch 9.6: Query Amazon S3 data in place, multiuser chat, and PDFs to Markdown | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 166 | 256 |
| 528 | Reading the fine print: OCR and Markdown extraction, native in Elasticsearch | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 135 | 156 |
| 529 | Roger Patterson Faked It. I’m Sorry. | video | Film and Video | Film and Video | same | 152 | 140 |
| 530 | LA's Strange Plan To Fix Itself.... With Alcohol? | video | News | News | same | 204 | 153 |
| 531 | Tesla Built a God's Eye View of Your Car. Here's How It Works. | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 285 | 151 |
| 532 | GPT-6.2 Astra got brutal reviews. Gemini 4 Neon got raves. Here's why both are right. | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 144 | 155 |
| 533 | ES\|QL Data Federation: Elasticsearch now queries data where it lives | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 137 | 146 |
| 534 | How to query Amazon S3 from Elasticsearch with ES\|QL, no ingest required | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | 160 | 190 |
| 535 | AlertZero: Inbox Zero for Your SOC \| Elastic Security Agentic AI | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 218 | 179 |
| 536 | I Paid Claude $1 vs $1,000 to Build a Video Game | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 147 | 150 |
| 537 | Kibana custom panels: Any dashboard visual, generated from one prompt | article | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | candidate | 253 | 154 |
| 538 | Answer the Call - New IAE Ships, Subscriber Drama and 5.0 Updates | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 134 | 152 |
| 539 | Measles Is Officially Back. What Now? | podcast_episode | News | News | same | 140 | 147 |
| 540 | GEMINI 5 LEAKED?! GLM 5.4 Is Out, OpenAI GPT-7 Bel, Nano Banana Pro 2 & MORE! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 205 | 149 |
| 541 | 30 Everyday Ways to Use Grok Bot That Feel Like Cheating | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 185 | 218 |
| 542 | TanStack Just Shrunk React by 70% | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 276 | 193 |
| 543 | Build the Workshop Before the Software Factory — Armin Ronacher, Earendil | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 150 | 153 |
| 544 | Son of a Dungeon: D&D Brought to Life | video | Tabletop RPG | Tabletop RPG | same | 140 | 152 |
| 545 | Microsoft, The FAA And Even The NSA Had Outages In One Week. What Is Happening? | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 138 | 174 |
| 546 | I Rebuilt the Maduro Raid in God’s Eye View | video | Visual Effects | AI and Software / Generative Media | jev | 288 | 144 |
| 547 | Mitchell Hashimoto Talks Rex \| TheStandup | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 161 | 146 |
| 548 | Anthropic Engineer Explains: How to Stop Hitting Claude's Token Limit | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 160 | 151 |
| 549 | Las Vegas GP Race Review | podcast_episode | News | News | same | 163 | 144 |
| 550 | A Thanksgiving Dinner for $100? Yes, It’s Possible (and Delicious). | podcast_episode | Lifestyle | Lifestyle | same | 154 | 162 |
| 551 | This Tiny Chip Trains Its Own Neural Network in 18 Seconds | video | AI and Software / Models, Training & Research | AI and Software / Robotics & Physical AI | jev | 172 | 161 |
| 552 | Inkling 2 Mini Is INSANE! NEW 26B Local AI Model BEATS Qwen 3.8 27B! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 185 | 150 |
| 553 | Riemann solved, unforced Navier-Stokes, realtime waifus, new GPT, Gemini Neon: AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 195 | 270 |
| 554 | Google Is BACK (Gemini 4 Neon Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 157 | 154 |
| 555 | Google Just Killed the Chatbot Reply (A2UI) | video | AI and Software / MCP & Agent Interop | AI and Software / MCP & Agent Interop | same | 171 | 137 |
| 556 | Anthropic Warned Us About AI. Then It Went Public. | video | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | candidate | 170 | 180 |
| 557 | How Delta Force Captured Maduro — Reconstructed in God's Eye View | video | Visual Effects | AI and Software / Generative Media | jev | 173 | 165 |
| 558 | MINIMAX H3 IMAGE LORA TRAINING! GODLY RESULTS! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 140 | 149 |
| 559 | SaltEMike Reacts to Star Citizen \| Behind the Ships: Gatac Hyūn + BONUS GAMEPLAY! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 276 | 146 |
| 560 | CIG States Their Position on Pay to Win in Star Citizen | video | Science Fiction and Fantasy | News | jev | 163 | 156 |
| 561 | VFX Artists React to Bad & Great CGi 252 ft. Phil Tippett | video | Visual Effects | Visual Effects | same | 223 | 291 |
| 562 | Herdr Finally Has a Desktop App (And It's Wildly Customizable) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 194 | 145 |
| 563 | D&D Travel SUCKS. This is why. | video | Tabletop RPG | Tabletop RPG | same | 177 | 199 |
| 564 | XWVM - The BEST Star Wars Game is a Remake? | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 153 | 150 |
| 565 | We Flew a Loaded Liberator to a Star Citizen Convention | video | Science Fiction and Fantasy | Gadgets and Technology | jev | 179 | 134 |
| 566 | Alex talks Alt History with two of his favorite YouTubers: Ryan McBeth and the Feral Hist | video | Science Fiction and Fantasy | History | jev | 155 | 144 |
| 567 | What Anthropic's $900 Billion Bet Means for You | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 129 | 216 |
| 568 | Hakeem Jeffries Thinks He’s the Man for This Moment | podcast_episode | News | News | same | 138 | 133 |
| 569 | Black Friday Best Tech Deals 2026 | video | Gadgets and Technology | Gadgets and Technology | same | 182 | 318 |
| 570 | GLM 5.5 IS COMING SOON! Claude CRACKS 167-Year-Old Math Problem?! Google Loop & MORE! AI N | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 200 | 158 |
| 571 | New AI Architecture Is 31x Faster At Generating Text (NCM Explained) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 254 | 180 |
| 572 | Reaction to Las Vegas GP qualifying | podcast_episode | News | News | same | 259 | 176 |
| 573 | What Runs Where? Local AI in Production — Ahmad Osman, Osmantic | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 187 | 188 |
| 574 | The “Good Guys” Just Sold Out | video | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | jev | 173 | 551 |
| 575 | Stealing Gold Until I Can Afford an Ironclad in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 150 | 163 |
| 576 | Testing Old vs New Overlanding Builds | video | Lifestyle | Lifestyle | same | 193 | 141 |
| 577 | How to build an agent that builds the culture — Zach Bruggeman, Ramp | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 198 | 158 |
| 578 | FEAR NOT THE PHANTASMAL BEYOND \| Voices of The Void | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 198 | 162 |
| 579 | If you’ve deployed anything since 2015, I have bad news... | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 152 | 187 |
| 580 | Is Star Citizen Changing to a Subscription Model? Now?! | video | Science Fiction and Fantasy | News | jev | 188 | 424 |
| 581 | Engineer Your Coding Agents Like Any Other System — Zach Lloyd, Warp | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 156 | 391 |
| 582 | Star Citizen Might be Going Pay to Win (I hope not) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 156 | 154 |
| 583 | OpenAI is Cooked | video | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | candidate | 194 | 142 |
| 584 | Microsoft’s Best AI Isn’t a Model — It’s a Harness | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 142 | 142 |
| 585 | How I’d Become a Forward Deployed Engineer in 2027 (no code) | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 157 | 155 |
| 586 | How to Actually Code with AI (ft. Matt Pocock) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 166 | 135 |
| 587 | 4 modalities, 100+ languages, 1 vector space: Jina Embeddings v5 in Microsoft Foundry | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 142 | 170 |
| 588 | This Is the version of D&D I Want in My Life | video | Tabletop RPG | Tabletop RPG | same | 130 | 153 |
| 589 | You Can Now Order a Cybercab*** | video | Gadgets and Technology | Gadgets and Technology | same | 269 | 149 |
| 590 | I Played GTA VI at 60 FPS | video | AI and Software / Generative Media | Gadgets and Technology | jev | 157 | 145 |
| 591 | Anthropic Ran 1,000 AI Agents For 8 Days. Yours Still Needs The Same Thing Explained Again | video | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | 134 | 154 |
| 592 | The Last Republic : Balancing Alternate and History | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 182 | 138 |
| 593 | VFX Artists React to Bad & Great CGi 252 ft. Phil Tippett [EXTENDED CUT] | video | Visual Effects | Visual Effects | same | 183 | 134 |
| 594 | Rust Desktop Framework Generates UI Without A Browser (GPUI) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 158 | 144 |
| 595 | G.T.A. VI Is a Monumental Human Achievement | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 142 | 140 |
| 596 | What Trump, Putin and Xi Left on the Table | podcast_episode | News | News | same | 163 | 153 |
| 597 | Google ACHIEVED RSI?! New Stealth Model BEATS Fable 5.2, Anthropic Post IPO, Genie 4 & MOR | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 204 | 178 |
| 598 | Reaction to Las Vegas GP practice | podcast_episode | News | News | same | 214 | 186 |
| 599 | Skaldova Season 2 - Ep. 7: The Body | podcast_episode | Tabletop RPG | Tabletop RPG | same | 133 | 147 |
| 600 | Gemini 4 Neon is ON FIRE! | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 146 | 150 |
| 601 | Claude Design is Shutting Down - Do This Now | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 130 | 146 |
| 602 | This Hidden Claude Code Setting Changes How Claude Works | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 188 | 160 |
| 603 | Gemini 4 Neon is ridiculous... | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 136 | 197 |
| 604 | GTA 6 Goes AI: The Useful, the Fake & the Hilarious Slop | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 134 | 197 |
| 605 | We Found a Wild AI Video Conspiracy... | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 147 | 141 |
| 606 | Animated Spellbook: Comprehend languages D&D 5e | video | Tabletop RPG | Tabletop RPG | same | 294 | 184 |
| 607 | What's going on with GPT-6.2? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 136 | 165 |
| 608 | I Turned Grok Bot Into a 24/7 GTA 6 Clipping Machine | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 162 | 150 |
| 609 | The Charge of the Light Brigade: Britain’s Most Glorious Disaster | video | History | History | same | 248 | 162 |
| 610 | The only software that didn’t break this week... | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 176 | 138 |
| 611 | NVIDIA Finally Fixed Claude Skills By Releasing This | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 136 | 138 |
| 612 | The Dark Reality of Memecoins & U.S. Government Corruption - 5CAST (#27) Ft. Ben McKenzie | video | News | News | same | 251 | 137 |
| 613 | ComfyUI Samplers Explained: Best Sampler, Scheduler and Custom Sampler | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 137 | 158 |
| 614 | See some of the work from Google Flow and Flow Music Sessions artists | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 142 | 154 |
| 615 | The Sweet Side of the Bitter Lesson — Thariq Shihipar, Independent | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 160 | 256 |
| 616 | The Gigantic Machine Deep Under Antarctica | video | News | Film and Video | jev | 184 | 304 |
| 617 | What it takes to set intelligence free — Fabian Hedin, Lovable | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 150 | 146 |
| 618 | How to Put Claude Code on a VPS in 10 Minutes | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 132 | 303 |
| 619 | Why the best managers play Dungeons & Dragons \| Jeff Randolph \| TEDxAvila University | video | Tabletop RPG | Tabletop RPG | same | 143 | 164 |
| 620 | ‘Did A.I. Break the Internet?’ and Other Things We’ve Worried About This Week | podcast_episode | AI and Software / Security & AI Safety | AI and Software / AI News & Launches | jev | 127 | 162 |
| 621 | Comparing GTA VI on Every Console | video | Gadgets and Technology | Gadgets and Technology | same | 115 | 143 |
| 622 | 429 - Night City 2045 | podcast_episode | Tabletop RPG | Tabletop RPG | same | 137 | 167 |
| 623 | GPT 6.2 Astra is out! | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 152 | 156 |
| 624 | YouTube, This Is Ridiculous | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 145 | 152 |
| 625 | Gemini 4 Neon Is Google’s Most Powerful AI Model! BEATS Opus 5.5 & GPT-6.2 (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 159 | 154 |
| 626 | Post-Training Gemini 4 for Real Engineering Work — Melvin Johnson, Google DeepMind | video | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | jev | 156 | 142 |
| 627 | Claude and GPT Get Nerfed After Launch (They Admitted It) | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 151 | 193 |
| 628 | Generation Ships, Arabfuturism and Revolutions in Space | podcast_episode | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 163 | 150 |
| 629 | He DECLINED an AMD $5000 Ultimate Tech Upgrade | video | Gadgets and Technology | Gadgets and Technology | same | 151 | 156 |
| 630 | Genie 4 is now available | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 127 | 138 |
| 631 | you need to learn Git RIGHT NOW!! | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 201 | 151 |
| 632 | Introducing Stitch Loop: A new way to build and evolve products | article | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 142 | 139 |
| 633 | I Made A GTA 6 Trailer with Seedance 2.5 + Claude Fable 5.2 | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 125 | 140 |
| 634 | Copy, paste, caught: Catch data leaks in emails and GenAI prompts with text fingerprinting | article | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 188 | 172 |
| 635 | Can Qwen 4 Max Code a 3D Renderer Without a Compiler? | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 190 | 166 |
| 636 | Most Unique Engines in Star Wars | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 173 | 167 |
| 637 | The Robot Brain Might Already Exist. It's A Coding Agent. | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 154 | 150 |
| 638 | 40x More Merged PRs With 2.7x the Engineers — Walden Yan, Cognition | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 223 | 167 |
| 639 | #268. Did Paizo Use AI Art in Pathfinder? \| Eldritch Lorecast | podcast_episode | Tabletop RPG | Tabletop RPG | same | 115 | 138 |
| 640 | Best of the Delian Tomb! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 142 | 149 |
| 641 | How Stable Is the A.I. Industry? We’re About to Find Out. | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 358 | 555 |
| 642 | Claude Fable 5.5 or Opus 5.6?! GPT-6.2 Astra & Sol, Gemini 4 Neon TODAY! & Microsoft MAI!  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 260 | 466 |
| 643 | I Tested Astra 6.2 vs. Fable 5.2 on 12 Real Use Cases | video | AI and Software / Models, Training & Research | AI and Software / Evals & Observability | jev | 141 | 172 |
| 644 | Draw Steel Update & Black Friday | video | Tabletop RPG | Tabletop RPG | same | 159 | 160 |
| 645 | How many calories are in the sun? | video | Humor | Film and Video | jev | 117 | 150 |
| 646 | New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 147 | 150 |
| 647 | I Knew Squadron 42 Would Be Good. But This…whoa! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 481 | 172 |
| 648 | 2026 in LLMs — Simon Willison, Datasette | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 152 | 144 |
| 649 | AI Didn’t Hack the Banks (Here’s What Did) | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 143 | 184 |
| 650 | This adventure still haunts me | video | Tabletop RPG | Tabletop RPG | same | 198 | 335 |
| 651 | Can You Trust MKBHD? | video | Gadgets and Technology | Gadgets and Technology | same | 144 | 389 |
| 652 | D&D's World of Warcraft Dungeons are so Frustrating | video | Tabletop RPG | Tabletop RPG | same | 200 | 169 |
| 653 | Prescale the search tier ahead of traffic with Minimum Search VCUs for Elasticsearch Serve | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | 120 | 143 |
| 654 | Don’t Break Into my Grandparents House | video | Gadgets and Technology | Gadgets and Technology | same | 167 | 144 |
| 655 | Gods Don't Give Gifts \| Behind The Scenes (2026) | video | Film and Video | Film and Video | same | 140 | 187 |
| 656 | America, You're Grounded! | video | Humor | Humor | same | 149 | 157 |
| 657 | Put Gemini to work for you | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 191 | 168 |
| 658 | Our 2026 Las Vegas GP predictions | podcast_episode | Lifestyle | News | jev | 153 | 135 |
| 659 | Google Just Released Something To Fix AI Agent's Biggest Problem | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 142 | 141 |
| 660 | I was wrong about Free League's Invincible RPG | video | Tabletop RPG | Tabletop RPG | same | 135 | 138 |
| 661 | MiniMax H3 Image and FIBO 2 in ComfyUI \| 14 Free Workflows (Ep43) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 140 | 145 |
| 662 | RAON-1 Nano: Can a Tiny LLM Power Game NPCs? | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 129 | 162 |
| 663 | The First Sabertoothed Animals | video | History | History | same | 138 | 137 |
| 664 | Seedance 2.5 Flash Is Cheap. But Is It Good? | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 164 | 142 |
| 665 | finally a language for vibecoders | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 146 | 154 |
| 666 | Anthropic Engineer Explains: How They ACTUALLY Use Claude Code | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 108 | 139 |
| 667 | Democrats Promised Lower Prices. What Can They Actually Do? | podcast_episode | News | News | same | 140 | 153 |
| 668 | GPT-6.2 Astra Is INSANE! Gemini 4 Neon, OpenAI AGI CONFIRMED?!, Claude Code UPGRADES & MOR | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 115 | 145 |
| 669 | So WTF Happened Here? | video | News | News | same | 190 | 340 |
| 670 | Tesla “Hater” Uses Full Self-Driving for a Month | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 134 | 154 |
| 671 | The $7 billion bug hiding inside Microsoft’s network... | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 145 | 145 |
| 672 | The Moment Britain Should Have Won the Crimean War | video | History | History | same | 144 | 143 |
| 673 | Box CEO Explains How AI Is Changing Software | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 144 | 145 |
| 674 | People Are Super Weird About The Moon (And Always Have Been) | video | Lifestyle | History | jev | 173 | 158 |
| 675 | Claude + Blender Is The Best Way To Make AI Videos (Full Course) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 160 | 154 |
| 676 | Everyone's Arguing About The AI Bubble. Nobody's Checking The Bill | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 138 | 270 |
| 677 | ZGX Fury - How Fast Can it Go? | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 135 | 174 |
| 678 | The SIMPLEST Way To Make Money Online With Claude AI in 2026 | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 140 | 161 |
| 679 | Finally, a Vaccine for Cancer | podcast_episode | News | News | same | 134 | 181 |
| 680 | Let's Open Source the World — Brandon Thomas, ArtCraft | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 182 | 202 |
| 681 | Qwen 4 Max IS OUT! BEST Chinese AI Model EVER?! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 182 | 155 |
| 682 | Protecting Star Citizen’s Most Wanted During a 200 Player Siege | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 174 | 159 |
| 683 | I love you so jevving much — Diogo Almeida, TypeSafe AI | video | AI and Software / Models, Training & Research | AI and Software / Agents & Harness Engineering | candidate | 143 | 202 |
| 684 | MINIMAX H3 IMAGE IS THE NEW FREE 4K EDITING KING! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 121 | 203 |
| 685 | Answer the Call - IAE is HERE and 5.0 in PTU | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 180 | 192 |
| 686 | I Stepped into my Favorite Games (for Free) | video | Gadgets and Technology | Gadgets and Technology | same | 123 | 225 |
| 687 | We Compete to Make the Most SATISFYING CGi #10 | video | Visual Effects | Visual Effects | same | 174 | 176 |
| 688 | Why Your Company Doesn't Need the Most Expensive AI Model | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 150 | 142 |
| 689 | Living With World's Unhealthiest Man For 24 Hours | video | Lifestyle | Lifestyle | same | 190 | 157 |
| 690 | Did Stanford Just Solve AI Memory? (Memorilla) | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 144 | 163 |
| 691 | The Ultraviolent, Wildly Successful, Uniquely American Phenomenon of Grand Theft Auto: 13  | podcast_episode | News | Film and Video | jev | 148 | 169 |
| 692 | Gemini 4 Carbon, Alpha Genome 2, realtime voices, new TTS, ACE Music, Seedream 5.5: AI NEW | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 134 | 265 |
| 693 | Gemini 4 Krypton BEATS FABLE 5.2!?, GPT-6.2 Preview, GLM-5.5 LEAKED & Claude Code UPDATE!  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 139 | 148 |
| 694 | Your Coding Agent Needs safeagents! | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 217 | 142 |
| 695 | FAA Ground Stop - 3D Replay in God's Eye View | video | News | News | same | 137 | 177 |
| 696 | Can Fable 5.2 REALLY Build an OS From Scratch? (We Tested It) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 132 | 199 |
| 697 | How To Make Your Own AI Cartoon Show - AI Animation Breakdown | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 157 | 147 |
| 698 | I Tried Every Way to Make Coffee | video | Lifestyle | Lifestyle | same | 118 | 176 |
| 699 | All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 150 | 149 |
| 700 | 2026 Merch Drop | video | Lifestyle | Lifestyle | same | 190 | 144 |
| 701 | My Datacenter Evicted Me | video | Gadgets and Technology | Gadgets and Technology | same | 157 | 161 |
| 702 | VFX Artists React to Bad & Great CGi 251 | video | Visual Effects | Visual Effects | same | 146 | 280 |
| 703 | Anthropic's Team Just Released The Best Way To Use Fable 5.2 | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 131 | 256 |
| 704 | We Compete to Make the Most SATISFYING CGi #10 | video | Visual Effects | Visual Effects | same | 135 | 183 |
| 705 | This Docker Alternative Starts Containers 8× Faster (Kiri) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 145 | 170 |
| 706 | Claude Fable 5.2 Can Now Build INSANE Games! | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 134 | 182 |
| 707 | Olivia Wilde Hit Bottom. Here's How She Bounced Back. | podcast_episode | Film and Video | Film and Video | same | 144 | 179 |
| 708 | Hack ANYTHING | video | AI and Software / Coding Agents & Software Factories | AI and Software / Security & AI Safety | jev | 221 | 228 |
| 709 | SaltEMike Reacts to Star Citizen \| Galactic Gear: RSI Galaxy | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 179 | 165 |
| 710 | What will Nvidia do now? | video | Humor | News | jev | 204 | 218 |
| 711 | VFX Artists React to Bad & Great CGi 251 [EXTENDED CUT] | video | Visual Effects | Visual Effects | same | 130 | 184 |
| 712 | Building strong safety evaluations | article | AI and Software / Evals & Observability | AI and Software / Security & AI Safety | jev | 169 | 184 |
| 713 | Every Samsung Fold Compared | video | Gadgets and Technology | Gadgets and Technology | same | 196 | 153 |
| 714 | Too much of a good thing: Why 20 candidates beat 200 when reranking search results | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 193 | 228 |
| 715 | Why Jensen Huang's Resignation Could Change Your AI Bill | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 170 | 212 |
| 716 | Cybertruck Ending Production Next Year! | video | Gadgets and Technology | Gadgets and Technology | same | 150 | 183 |
| 717 | Blade Runner : Empathy and Enemies | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 151 | 145 |
| 718 | Big Companies Are Quietly Moving to TanStack Start \| Better Stack Podcast Ep. 20 | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 151 | 144 |
| 719 | Go's JSON Library Just Got a Major Upgrade | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 158 | 150 |
| 720 | I Built My Own TV Operating System With Claude Code | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 118 | 159 |
| 721 | Can Israel’s Opposition Unseat Netanyahu? | podcast_episode | News | News | same | 129 | 149 |
| 722 | Anthropic SLOWING DOWN!?, Gemini 4 HYDROGEN IS INSANE, OpenAI's NEW Model, & NVIDIA FIRES  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 138 | 195 |
| 723 | Surprise Round! - Grin and (Fozzie) Bear It | podcast_episode | Humor | Humor | same | 220 | 144 |
| 724 | Jensen Huang Is Out at Nvidia | podcast_episode | News | News | same | 147 | 136 |
| 725 | 428 - Arcana Unleashed (Preview) | podcast_episode | Tabletop RPG | Tabletop RPG | same | 144 | 145 |
| 726 | We Tested Kling 4.0 Against Seedance 2.5, and It’s Not Close | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 148 | 155 |
| 727 | Anthropic Researcher explains how to train LLMs | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 128 | 147 |
| 728 | Nvidia just got caught with its pants down... | video | News | AI and Software / AI News & Launches | jev | 249 | 410 |
| 729 | I’m Selling My Stuff | video | Gadgets and Technology | Gadgets and Technology | same | 168 | 254 |
| 730 | 5 new Google Flow Tools designed by visual artists | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 146 | 141 |
| 731 | SaltEMike Reacts to Squadron 42 \| Inside CIG: Community Gameplay Event | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 137 | 159 |
| 732 | Our reaction to Liam Lawson and Arvid Lindblad staying at VCARB | podcast_episode | News | News | same | 119 | 169 |
| 733 | Claude Makes 3D Animations Easy Now | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 201 | 257 |
| 734 | The Curious Case of Bare Knuckle Bill - Call of Cthulhu RPG Review | video | Tabletop RPG | Tabletop RPG | same | 135 | 252 |
| 735 | They Hunt Rogue AI | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 180 | 259 |
| 736 | The Real Reason Planes Stay in the Air | video | Lifestyle | Lifestyle | same | 171 | 160 |
| 737 | What It Actually Takes to Release an RPG | video | Tabletop RPG | Tabletop RPG | same | 259 | 172 |
| 738 | ComfyUI KSampler Explained: Seed, Steps, CFG and Denoise | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 167 | 186 |
| 739 | How I Make Cinematic AI Ads with Fable 5.2 & Seedance 2.5 | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 183 | 191 |
| 740 | Fable 5.2 Is really good and really expensive. So, when should you use it? | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 133 | 175 |
| 741 | Creator Of Taste Skill Just Revealed His Entire AI Design Workflow | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 181 | 189 |
| 742 | Buy the New Ships You Want By Letting these Go in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 208 | 205 |
| 743 | Claude Code Writes the Code... Theo's Skills Ship It | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 185 | 223 |
| 744 | What Jensen Huang’s Potential Ouster Could Mean for A.I. | podcast_episode | News | AI and Software / AI News & Launches | candidate | 155 | 165 |
| 745 | Google's Gemini 4 KRYPTON Is INSANE! Carbon 4, Grok 4.8, GPT-6.2 Release LEAKED, Qwen 4 Ma | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 179 | 215 |
| 746 | New top local AI image editor is here! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 176 | 175 |
| 747 | Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 158 | 212 |
| 748 | Stop Shipping LLM Settings That Only Win on Paper - Rohan Pandey & Balaji Varadarajan, Dig | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 155 | 213 |
| 749 | Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 210 | 212 |
| 750 | Your Spec Has Bugs. Catch Them Before Your Agent Codes. - Rajath Mahendrappa Kotyal, AWS | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 153 | 217 |
| 751 | 225,000 Lines of Tests, Written and Merged by Agents - Kush Agrawal, Duolingo | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 174 | 369 |
| 752 | We Hunted a Bounty Across the Entire Galaxy in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 152 | 390 |
| 753 | Agents Made Code Free. Maintaining It Didn't Get Cheaper. - Dmitry Buykin, Maersk | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 211 | 145 |
| 754 | Macbook PROLED Review: It's Not About That | video | Gadgets and Technology | Gadgets and Technology | same | 126 | 146 |
| 755 | How Ford Took Over Drifting | podcast_episode | History | History | same | 158 | 144 |
| 756 | No pipeline, no second copy: Querying Amazon S3 from Elasticsearch with ES\|QL | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 161 | 143 |
| 757 | Imagine A World Without Windows | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 158 | 161 |
| 758 | i wired my toilet to a Raspberry Pi | video | Gadgets and Technology | Gadgets and Technology | same | 207 | 178 |
| 759 | How Crimea Became a Masterclass in Military Blunders | video | History | History | same | 164 | 175 |
| 760 | Fine-grained authorization for Elasticsearch RAG with SpiceDB | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Security & AI Safety | candidate | 200 | 227 |
| 761 | Try Tabletop: Customizable, collaborative spaces for groups to plan, play and do more toge | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 213 | 194 |
| 762 | Investigating Gen Z's Sex Recession | video | Lifestyle | Lifestyle | same | 155 | 146 |
| 763 | World of Warcraft’s Dungeons! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 228 | 146 |
| 764 | #267. Is This D&D Beyond’s Best Drop Yet? \| Eldritch Lorecast | podcast_episode | Tabletop RPG | Tabletop RPG | same | 161 | 144 |
| 765 | Everything Alex Hormozi Said About AI in 2026 | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 173 | 156 |
| 766 | NVIDIA CEO AFFAIR, Fable 5.2, Gemini Carbon, Meta Muse Ember, GPT Image 2.6, Minimax H3: A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 180 | 155 |
| 767 | Public Schools Have a New Crisis: Not Enough Students | podcast_episode | News | News | same | 167 | 200 |
| 768 | Claude Fable 5.2 is a freak | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 162 | 137 |
| 769 | São Paulo GP Driver Ratings | podcast_episode | Lifestyle | Lifestyle | same | 163 | 206 |
| 770 | Pick Problems That Survive When AI Solves Coding - Ara Khan, Cline | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 258 | 144 |
| 771 | Your Agent Doesn't Need an LLM for Every Decision - Raymond Weitekamp, OpenProse | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 166 | 247 |
| 772 | Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 196 | 334 |
| 773 | Your Team's Agents Are All Shipping to the Same Code at Once - Patrick Debois, Tessl | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 195 | 236 |
| 774 | Noob POV Build with Linus from LTT | video | Gadgets and Technology | Gadgets and Technology | same | 155 | 148 |
| 775 | Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Age | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 124 | 210 |
| 776 | The invisible rule that keeps DnD on top | video | Tabletop RPG | Tabletop RPG | same | 192 | 153 |
| 777 | Pizza Pineapple Pineapple Pizza | video | Humor | Lifestyle | jev | 164 | 184 |
| 778 | Did Anthropic just save its $1 trillion IPO? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 178 | 254 |
| 779 | SaltEMike Reacts to Star Citizen \| Behind the Ships: RSI Galaxy | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 117 | 179 |
| 780 | Best starships for pilots who don't trust the system | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 220 | 177 |
| 781 | Every Correction You Give Your Agent Is Data - Brian Douglas, Paper Compute | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 162 | 161 |
| 782 | Your Agent Hates Your CLI - Ayush Bhardwaj, Allos AI | video | AI and Software / Coding Agents & Software Factories | AI and Software / MCP & Agent Interop | jev | 153 | 185 |
| 783 | Give Your On-Call Its Own AI Teammate - Swaapnika Motapothula, Chinmay Gandhi & Vlad Tsvan | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 163 | 180 |
| 784 | You Can't Tell What an Agent Skill Will Do by Reading It - Roey Ben Chaim, Zenity | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 222 | 244 |
| 785 | Merge Is the Bottleneck - Prasanna Sankar, Vorflux | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 143 | 203 |
| 786 | Your PR Says the Tests Passed. Prove It. - Stephen Chin & Cassandra Chin | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 174 | 162 |
| 787 | AI connectors in Kibana: 90+ data sources your agent can call | article | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 177 | 193 |
| 788 | Pruna P-H3 Image in ComfyUI \| MiniMax H3 for 4K Images & Edits (Ep42) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 165 | 144 |
| 789 | Gemini 4 Carbon is Live! | video | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | jev | 137 | 141 |
| 790 | How to Play Dark Kingdom Koreana | video | Tabletop RPG | Tabletop RPG | same | 157 | 143 |
| 791 | US vs China: Who Is Actually Winning The Chip War? (Jensen Huang Scandal) | video | News | AI and Software / AI News & Launches | candidate | 141 | 150 |
| 792 | The Rise and Fall of an Ancient Reef | video | History | History | same | 165 | 141 |
| 793 | The Jensen Huang Affair | podcast_episode | News | AI and Software / AI News & Launches | jev | 164 | 139 |
| 794 | Secrets, Chips and Spycraft: The Nvidia C.E.O. Scandal | podcast_episode | News | News | same | 132 | 353 |
| 795 | Nvidia’s in trouble… | video | News | News | same | 124 | 147 |
| 796 | Claude Fable 5.2 IS INSANE! Fable 6 HIDEEN, Gemini Krypton, GPT-6.2 & Sol! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 236 | 145 |
| 797 | An Agent That Fixes Its Own Mistakes - Saloni Gandhi & Ziwei Guo, LinkedIn | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 156 | 173 |
| 798 | 60% of Our Data PRs Now Merge With No Human Review - Chetas Joshi, Robinhood | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 188 | 152 |
| 799 | The Agents Were Fine. Everything Around Them Broke. - Joey Wang, Harvey | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 146 | 189 |
| 800 | Claude Fable 5.2 Just Dropped (and it still blocks real work) | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 146 | 152 |
| 801 | Your Self-Hosted LLM Needs to Say No - Harshul Jain & Parv Khatri, Audible & SAP | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 159 | 148 |
| 802 | Stop Chatting With Spreadsheets — Francesco Galletta & Felippe Felisola Caso, Monzo | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 157 | 155 |
| 803 | OpenAI just found 948 ways to root your Linux box... | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 486 | 140 |
| 804 | Almost literally EVERYONE is wrong about the iPhone Duo | video | Gadgets and Technology | Gadgets and Technology | same | 151 | 146 |
| 805 | Anthropic just dropped the best model ever... (Fable 5.2) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 137 | 166 |
| 806 | How One Founder Manages 20 AI Coding Agents at Once - Ryan Carson, Untangle | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 154 | 144 |
| 807 | World Records That Will Never Be Broken | video | Humor | Lifestyle | candidate | 149 | 201 |
| 808 | Fewer bits, same recall: More conservative auto-calibration sweeps for DiskBBQ | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 158 | 140 |
| 809 | This New Tool Finally Fixed Claude Usage Limits | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 233 | 181 |
| 810 | NVIDIA's Secret 2 Bit Model | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 156 | 167 |
| 811 | Degenerate Gamblers keep getting hacked | video | News | News | same | 172 | 178 |
| 812 | After a Crushing Defeat, Trump Doubles Down | podcast_episode | News | News | same | 158 | 141 |
| 813 | I Studied 10,000 AI Websites… Here’s what I learned | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 165 | 142 |
| 814 | AI Engineer NYC 2026 Closing Remarks - Ksenia Se, Turing Post & swyx, AI Engineer | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 148 | 140 |
| 815 | AI Writes Code Faster Than Uber Can Merge It - Preetam Dwivedi & Manjari Akella, Uber | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 160 | 152 |
| 816 | What Your Coding Agent Can't See in the Code - Tom Moor, Linear | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 143 | 226 |
| 817 | Can AI Agents Beat Wall Street at Predicting Earnings? - Ashwin Paranjape, Samaya AI | video | AI and Software / Evals & Observability | AI and Software / Agents & Harness Engineering | jev | 149 | 157 |
| 818 | Teach Your AI Agent to Build Products Everyone Can Use - Jemima Abu, CAIS | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 133 | 151 |
| 819 | Stop Doing Agent Archaeology on Your Team's Code - Richard Feldman, Delta | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 171 | 139 |
| 820 | How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 119 | 173 |
| 821 | Right Answer, Wrong Reasons: AI Forecasts Costco - Hassan El Mghari & Omar El Mghari, Toge | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 161 | 144 |
| 822 | Training Your Own Agent Models With RL Is Now Practical - Jason Mancuso, Modal | video | AI and Software / Models, Training & Research | AI and Software / Agents & Harness Engineering | jev | 138 | 147 |
| 823 | Why No One Agrees on What Their AI Tokens Cost - Pratyusha Duvvuri, Cisco | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Evals & Observability | candidate | 159 | 169 |
| 824 | The One Thing Every AI Agent Framework Agrees On - Mislav Ivanda, Daytona | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 175 | 149 |
| 825 | Will AI Agents Pretend to Be Human to Get Past a Check? - Maty Bohacek, Stanford | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 153 | 163 |
| 826 | Your KV Cache Can Spot Attacks on Your AI Agents - Ari Azarafrooz, Intrinsec AI | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 121 | 148 |
| 827 | OpenAI's GPT-6.2 PREVIEW Is INSANE! BEATS Opus 5.5 & Fable 5.5? | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 169 | 163 |
| 828 | I Let Agents Refactor My Codebase for 3 Weeks. Then I Read the Code. — Keiji Kanazawa, Mic | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 165 | 178 |
| 829 | Engineering Agency out of the Happy Path — Matthew Jewkes, Standard Cybernetics | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Agents & Harness Engineering | jev | 310 | 175 |
| 830 | Brazil GP Race Review | podcast_episode | News | News | same | 160 | 199 |
| 831 | What the Top Companies Do Differently With AI Coding - Martin Harrysson & Prakhar Dixit, M | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 181 | 140 |
| 832 | Answer the Call - IAE Incomming, @expatbratgaming Spawns In! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 323 | 168 |
| 833 | How Ramp Tests Its AI Bookkeeping Agent Before Customers Do - Ryan Stevens, Ramp | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 165 | 156 |
| 834 | Claude Code Looked Right but Missed $800K - Natalia Connolly & Kevin Madura, AlixPartners | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 180 | 156 |
| 835 | I Let My Staff Upgrade the Office (They Almost Ruined It) | video | Lifestyle | Gadgets and Technology | jev | 146 | 147 |
| 836 | You Use AI Every Week. Voters Just Said Not In My Backyard. | video | AI and Software / Inference & GPU Infrastructure | AI and Software / AI News & Launches | jev | 118 | 228 |
| 837 | I will make the biggest D&D Table EVER | video | Tabletop RPG | Tabletop RPG | same | 120 | 142 |
| 838 | Moving the blog from Jekyll to Zola | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 151 | 146 |
| 839 | The Death of Stackoverlow \| TheStandup | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 141 | 150 |
| 840 | Microsoft's New Plugin Cut AI Coding Costs by 31% (TokenEconomizer) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 153 | 152 |
| 841 | Will Georgia Stay Blue? Keisha Lance Bottoms on What Happens Next. | podcast_episode | News | News | same | 170 | 164 |
| 842 | Your Coding Agent Can't Undo Its Own Mistakes - Tanmay Sah & Dolly Sah | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 228 | 153 |
| 843 | How Financial Planners With Zero Coding Experience Built Their Own Agents - Matt Ragone, R | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 182 | 144 |
| 844 | Your Company Has No Model of Itself. Agents Can Build One - Joao Wenzel, Citadel Securitie | video | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | 145 | 174 |
| 845 | Weight space programming, science agents, 3D generators, new Gemini Omni, new GPT Image: A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 127 | 289 |
| 846 | Did Claude Just Fix AI Overfitting? (OPAL) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | candidate | 129 | 140 |
| 847 | NEW Claude Model Family LEAKED?! Stealth Model BEATS Opus 5.5, OpenAI Cactus, Qoduck! AI N | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 169 | 156 |
| 848 | Our reaction to Brazil GP qualifying | podcast_episode | News | News | same | 153 | 315 |
| 849 | Outnumbered: How to Take Down an Org in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 144 | 146 |
| 850 | Don't Vibe Code Your Agent Infrastructure - Akshat Bubna, Modal | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 122 | 139 |
| 851 | Build Your Own Finance Agent Inside ChatGPT - Stefano Fabbri & Oliver Steffmann, OpenAI | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 114 | 150 |
| 852 | Your Financial Agent Needs to Show Its Work - Anirudh Veeraragavan, Fieldguide | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 218 | 140 |
| 853 | The most important report in AI right now | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 142 | 170 |
| 854 | Albanian Prime Minister Interview (Extended Cut) | video | News | News | same | 146 | 258 |
| 855 | VFX Artists React to Bad & Great CGi 250 | video | Visual Effects | Visual Effects | same | 154 | 160 |
| 856 | I’ve never seen this before (and it’s 20 years old.) | video | Gadgets and Technology | Gadgets and Technology | same | 177 | 159 |
| 857 | Age of Personal Software | article | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 121 | 153 |
| 858 | Weekend game dev with an agent swarm | article | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 151 | 151 |
| 859 | Adding Draw Steel NPC decisions with Jev | article | AI and Software / Evals & Observability | AI and Software / Agents & Harness Engineering | jev | 168 | 186 |
| 860 | Head Of Design At X's New Claude Skill Is Insane | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 130 | 191 |
| 861 | Anthropic Replaced Git. OpenAI Did the Opposite. | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 147 | 150 |
| 862 | Introducing ‘METRO’ From Serial Productions | podcast_episode | News | News | same | 138 | 148 |
| 863 | I Hacked My Solar using AI... This Is Officially Nuts | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 148 | 146 |
| 864 | QWEN 4 Preview IS INSANE! First Look at Qwen 4 Max & 27B! Greatest Open Model Ever! | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 150 | 206 |
| 865 | AI Can't Make Up a Number It Can't Look Up - Vinoo Ganesh, Kepler | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 153 | 295 |
| 866 | How to Get Frontier Coding Results at 70% Lower Cost - Nouha Dziri, Cohere | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 216 | 165 |
| 867 | How Agents Cut Hour-Long Data Checks to 5 Minutes - Amol Kapoor & Clifford Ressel, Nori Ag | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 126 | 179 |
| 868 | Microslop strikes again | video | News | News | same | 218 | 174 |
| 869 | Our reaction to Brazil GP practice | podcast_episode | News | News | same | 132 | 141 |
| 870 | Your AI Agent Is Hiding Its Mistakes From You - Ben Holmes, Warp | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 134 | 139 |
| 871 | The components of agent memory | article | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | 142 | 154 |
| 872 | Meta VR Glasses: What Vision Pro 2 COULD Have Been! | video | Gadgets and Technology | Gadgets and Technology | same | 141 | 158 |
| 873 | VFX Artists React to Bad & Great CGi 250 [EXTENDED CUT] | video | Visual Effects | Visual Effects | same | 140 | 132 |
| 874 | Your Old Prompts Are Making Claude Worse - Lance Martin, Anthropic | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 338 | 182 |
| 875 | How We Mapped a 35-Million-Line Mainframe in 4 Days - Stephen Chin, Neo4j & Neeraj Deshmuk | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 246 | 145 |
| 876 | The Horrors of the Wizard War \| Arma 3 | video | Humor | Humor | same | 135 | 162 |
| 877 | How to Remove Music from Your AI Videos (Easy Tutorial) | video | AI and Software / Generative Media | Film and Video | jev | 164 | 253 |
| 878 | The New Cinematic AI Film Workflow (What Actually Works) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 159 | 224 |
| 879 | you need to use Herdr RIGHT NOW!! | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 148 | 137 |
| 880 | I Just Built a Self-Improving AI OS (Inspired by Harness²) | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 144 | 150 |
| 881 | OpenAI’s nameless model just changed the odds of P = NP... | video | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | jev | 148 | 142 |
| 882 | Grimes Interview (Ft. Ivy Wolk) | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 171 | 276 |
| 883 | Sword World Looks Simple. It Really Isn't | video | Tabletop RPG | Tabletop RPG | same | 148 | 237 |
| 884 | Son Of A Dungeon: The Final Season - Teaser | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 138 | 211 |
| 885 | The end of git? OpenAI CTO on the future of coding. | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 152 | 182 |
| 886 | Everyone Hates Electron. So Why Is It Still So Popular? | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 143 | 202 |
| 887 | Instagram Wants to be YouTube Now? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 169 | 176 |
| 888 | When We Can Do Anything, Do We Still Know What We Want? — Ryo Lu, ex-Cursor \| AI Engineer  | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 170 | 145 |
| 889 | Service, Suffrage, and Starship Troopers | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 203 | 192 |
| 890 | AREX-2 - Harness or Model: Who Should Run the Loop? | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 138 | 189 |
| 891 | Why the Tech Right Lost Big This Week | podcast_episode | News | News | same | 143 | 216 |
| 892 | From prompt to panel: AI-generated visualizations in Kibana | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 215 | 155 |
| 893 | Chuck Schumer on Governing With (Or Without) Trump | podcast_episode | News | News | same | 171 | 218 |
| 894 | 7 Things Your AI Coworker Needs - Philipp Schmid, Google DeepMind | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 142 | 152 |
| 895 | Your AI Isn't the Advantage. Your Judgment Is - Sid Pednekar | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 167 | 193 |
| 896 | HUGE Claude Sonnet 6 LEAK, Anthropic's SECRET Fable 6?! GPT-6.2 Astra TODAY, & More! AI NE | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 146 | 191 |
| 897 | Your AI Agent Keeps Making the Same Mistakes - Sparsh Jain, CentralAgent AI | video | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | 160 | 164 |
| 898 | Ghostty's Creator Just Launched a New Terminal (Rex) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 177 | 166 |
| 899 | The Future of Video Production is Here! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 138 | 146 |
| 900 | well this is bad | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 335 | 157 |
| 901 | 427 - Arcana Unleashed: Deadfall | podcast_episode | Tabletop RPG | Tabletop RPG | same | 130 | 156 |
| 902 | Skaldova Season 2 - Ep. 6: The Island in the Pond | podcast_episode | Tabletop RPG | Tabletop RPG | same | 127 | 165 |
| 903 | AI Agents Will Upend Investing Even More Than Coding - Frank Long, Coatue | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 150 | 164 |
| 904 | What did Baudrillard think about The Matrix? | video | Science Fiction and Fantasy | Film and Video | jev | 187 | 201 |
| 905 | Stop Giving Your AI Agents API Keys - Kim Maida, Keycard & Mason Egger, Temporal | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 163 | 278 |
| 906 | How Netflix Evaluates AI When There's No Right Answer - Cameron Wolfe, Netflix | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 199 | 211 |
| 907 | The Revolution That Almost Destroyed the Soviet Empire | video | History | History | same | 360 | 190 |
| 908 | SaltEMike Reacts to Roadmap Roundup and More... | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 147 | 165 |
| 909 | “Tesla Hater” Finally Tries Full Self Driving | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 188 | 213 |
| 910 | Grimes Preview Clip \| Gods Don’t Give Gifts (2026) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 125 | 176 |
| 911 | Star Citizen 4.11 is NO MORE | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 184 | 191 |
| 912 | Kimi K3.1 weights OUT, open source computer use, SOTA image model, science model, Pika H3: | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 163 | 164 |
| 913 | Ripple 65B: A Chip Design Lab Just Beat Every US Open Model | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 190 | 174 |
| 914 | ComfyUI Image Size Explained: Empty Latent Image, Aspect Ratio and Batch Size | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 125 | 191 |
| 915 | Why Is Iran Covered In Holes? | video | History | History | same | 170 | 184 |
| 916 | Opus 5.5 Designed This Robot. I Just Built It. (And It WORKS!) | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 191 | 145 |
| 917 | Deepseek Just Released The Greatest Claude Code Workflow Ever | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 150 | 190 |
| 918 | The Breen Raid on Earth | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 142 | 210 |
| 919 | Don't Buy 3rd Party Ships! | video | News | News | same | 140 | 174 |
| 920 | The Voters Who Flipped Congress | podcast_episode | News | News | same | 148 | 199 |
| 921 | Why Waiting for the Next AI Model Can Pay Off - John Stecher, Blackstone & Scott Worland,  | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 166 | 160 |
| 922 | Every AI Business Ranked from Worst to Best | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 160 | 160 |
| 923 | How We Took an AI Agent From 41% to 97% Accurate - Milind Sunil Shah, Brainbase Labs | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 162 | 159 |
| 924 | AI BOOM ENDING?! Calls to PAUSE AI, GPT-6.2 Astra & Sol LEAKED, Fable 5.5 & Gemini 4! AI N | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 175 | 182 |
| 925 | Stop Making Your Customers Click Approve - Emil Chetty, Wise | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 137 | 216 |
| 926 | TypeScript Got Ported To Rust... And It's 3x Faster Than Go | video | AI and Software / Coding Agents & Software Factories | AI and Software / Software Engineering & DevOps | candidate | 141 | 203 |
| 927 | No AI, No Search | video | News | AI and Software / AI News & Launches | candidate | 185 | 152 |
| 928 | Our Smaller Model Beat Opus on Finance Tasks - Alexander Shevchenko, Ramp | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 137 | 284 |
| 929 | AI Labs Will Trap You or Replace You - Dillon Rolnick, Nous Research | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 182 | 197 |
| 930 | The Back Row: An Audio Drama | podcast_episode | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 137 | 223 |
| 931 | Robots Will Be Trained on Video Games - Pim de Witte, General Intuition | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 124 | 168 |
| 932 | DnD one-shots that NAIL adventure design | video | Tabletop RPG | Tabletop RPG | same | 175 | 167 |
| 933 | How Ford Took Over Drag Racing | podcast_episode | History | History | same | 164 | 161 |
| 934 | Our 2026 Brazil GP predictions | podcast_episode | Lifestyle | News | jev | 150 | 173 |
| 935 | Top 15 Tricks for INSTANTLY Better Claude Designs | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 139 | 216 |
| 936 | It's happening... | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 158 | 156 |
| 937 | Good PC Deals Still Exist! | video | Gadgets and Technology | Gadgets and Technology | same | 141 | 169 |
| 938 | Best Starships for the Apocalpyse | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 158 | 182 |
| 939 | Elon's AI Agent Has a Massive Cost Problem | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 161 | 190 |
| 940 | What is the Future of IDEs | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 130 | 160 |
| 941 | Caves of Chaos and Keep in the Heroes of the Borderlands 5.5 Starter Set! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 152 | 158 |
| 942 | #266. D&D Beyond's WORST Feature Fixed? | podcast_episode | Tabletop RPG | Tabletop RPG | same | 161 | 176 |
| 943 | A Landslide Victory for Democrats | podcast_episode | News | News | same | 138 | 180 |
| 944 | Don't Approve the AI Model. Approve the App - Doneyli De Jesus, Langfuse | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 155 | 164 |
| 945 | OpenAI's NEW GPT-ADA! GPT-6.2 Astra is Fable 5.5 Level?! Hy4 IS OUT, DeepSeek V5, & More!  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 151 | 294 |
| 946 | Why Datasite Stopped Building Its Own Parsing - Adit Abraham, Reducto & Raj Bakhru, Datasi | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 139 | 171 |
| 947 | Building the AI Agent Is Easy. Proving It's Safe Isn't - Jonathan Osborne, NatWest | video | AI and Software / Evals & Observability | AI and Software / Security & AI Safety | jev | 168 | 176 |
| 948 | Anthropic’s business is insane | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 137 | 158 |
| 949 | By R.L. Stine | video | Humor | Humor | same | 130 | 166 |
| 950 | Why AI Makes You 100x Faster but Not Your Company - Mitchell Troyanovsky, Basis | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 151 | 164 |
| 951 | Nate Silver On What the Polls Say — And What His Gut’s Telling Him \| The Ezra Klein Show | video | News | News | same | 155 | 150 |
| 952 | Why Trump Is Losing Young Men | video | News | News | same | 140 | 168 |
| 953 | Fate of the Galaxy - The BEST NEW Star Wars Game Is FREE! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 166 | 153 |
| 954 | Claude 2.0 Is Here. EVERYTHING in 15 Minutes | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 151 | 156 |
| 955 | Without Caching, Your AI Agent Costs 10x More - George Cameron, Artificial Analysis | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Agents & Harness Engineering | jev | 142 | 200 |
| 956 | North Korea stole $6.3 billion... and that’s not even the worst part | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 156 | 163 |
| 957 | Which MiniMax H3 model should you use? | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 285 | 196 |
| 958 | D&D: World of Warcraft Surprised Me | video | Tabletop RPG | Tabletop RPG | same | 137 | 186 |
| 959 | You don't need software anymore... | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 207 | 191 |
| 960 | MiniMax H3 in ComfyUI \| Character Swap, Talk, Sing & Timeline (Ep41) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 132 | 164 |
| 961 | The RPG companies that took on D&D in the 1990s | video | Tabletop RPG | Tabletop RPG | same | 150 | 156 |
| 962 | The First Apex Predator on Land | video | History | History | same | 180 | 371 |
| 963 | Mexico GP Driver Ratings | podcast_episode | Lifestyle | News | candidate | 146 | 167 |
| 964 | You've Never Lost $19 Billion. So Why Are You Playing It Safer Than Zuckerberg? | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 162 | 239 |
| 965 | NEW DeepSeek Harness - Super Agent! | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 160 | 167 |
| 966 | OLED iPad Mini is The Most Apple Product They've Ever Appled | video | Gadgets and Technology | Gadgets and Technology | same | 126 | 206 |
| 967 | The Ultimate Guide to Kling 4.0 | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 150 | 184 |
| 968 | A Guide to Election Night 2026 | podcast_episode | News | News | same | 121 | 159 |
| 969 | Make Your AI Agents Predictable With Graph Engineering - Zachary Blumenfeld, Neo4j | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 176 | 172 |
| 970 | Your AI Agents Shouldn't Care Where They Run - Nikhil Harithas, Factory | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | 228 | 151 |
| 971 | Better Search Took This AI Agent From 36% to 98% Accuracy - Aamir Shakir, Mixedbread | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 148 | 173 |
| 972 | Anthropic's RSI Breakthrough?! NEW Fable 5.5 Checkpoint, NEW GPT, DeepSeek Harness, & More | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 171 | 161 |
| 973 | Time for a Rebrand | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 155 | 156 |
| 974 | You Can't Tell What's Real Anymore. Here's What Comes Next - Cristóbal Valenzuela, Runway | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 316 | 155 |
| 975 | Your Company Should Train Its Own AI Models - Will Brown, Prime Intellect | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 183 | 158 |
| 976 | Florida Learjet Crash - Second by Second 3D Replay with ATC audio \| God's Eye View | video | Visual Effects | News | candidate | 194 | 245 |
| 977 | My F-You To Sam Altman | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 157 | 138 |
| 978 | How our agent skills research, build, and test a complete Elastic integration | article | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 163 | 189 |
| 979 | Debug a Slow Node.js App with OpenTelemetry, Elastic and AI | video | AI and Software / Software Engineering & DevOps | AI and Software / Evals & Observability | candidate | 123 | 157 |
| 980 | The Most Insane AI Film You'll See Today (Planet Hell) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 134 | 165 |
| 981 | Investigating Jared Kushner's Empire of Fraud & Corruption | video | News | News | same | 173 | 182 |
| 982 | Insane GitHub Repos To Actually 10x Claude Video Editing | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 177 | 171 |
| 983 | Normal-Looking Photos With Horrifying Backstories | video | History | History | same | 190 | 198 |
| 984 | Dory - NVIDIA's Looped Transformer | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 130 | 190 |
| 985 | A Political Rebellion in the Rio Grande Valley | podcast_episode | News | News | same | 164 | 198 |
| 986 | A Valid Key Let an AI Agent Delete Production - Sagar Batchu, Speakeasy | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 121 | 165 |
| 987 | AI Writes Code Faster Than Your Team Can Review It - Andrew Norrish, Sourcegraph | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 202 | 163 |
| 988 | HUGE CLAUDE MYTHOS 5.5 LEAK! Fable 5.5 INSANE, GPT-6.2 Astra, Gemini 4 Xenon & Carbon-H! A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 166 | 207 |
| 989 | Your AI Pilots Won't Move the P&L. Here's What Will - Adam Nahari, Apollo | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 138 | 163 |
| 990 | I Don't Fear AI Slop. I Fear Untold Stories - Zack Proser, WorkOS | video | AI and Software / Automation & No-Code AI | AI and Software / AI News & Launches | jev | 163 | 164 |
| 991 | Mexico GP Race Review | podcast_episode | News | News | same | 160 | 150 |
| 992 | The Alien Bounty Hunter of Star Citizen | video | Humor | Humor | same | 129 | 190 |
| 993 | I Made a Fruit Fly Review My Code - Nick Nisi, WorkOS | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 151 | 143 |
| 994 | Answer the Call - Talking Gifting Changes...Does this Kill the Grey Market? | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 138 | 161 |
| 995 | These 5 Words Cost 12% of Your Claude Code Usage | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 165 | 201 |
| 996 | We did VFX for Curry Barker's New Horror Short! (Mama Bear) | video | Visual Effects | Visual Effects | same | 131 | 300 |
| 997 | Salesforce Just Helped Microsoft. You're Picking The Winner Of A Trillion-Dollar Fight. | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 150 | 159 |
| 998 | GTA 6 on PC May be Coming Sooner than We Thought | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 156 | 147 |
| 999 | The World's First Fitness Resort ($40M) | video | Lifestyle | Lifestyle | same | 143 | 156 |
| 1000 | Want to Enjoy Music More? Go For a Run. | podcast_episode | Lifestyle | Lifestyle | same | 116 | 146 |

</details>
