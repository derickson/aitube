# Categorizer experiment: Jev vs Jina decision v1 (local 5090, before fix)

Run `jev-vs-Jina-decision-v1-local-5090-before-fix--20261215T2043`, started 2026-12-15 20:43 UTC. Offline only: AI Tube's ingest path still categorizes with Jev.

## Setup

| | |
|---|---|
| Items | 1000 most recently discovered items Jev had already categorized |
| Jev | `~typesafe/jev-latest` via OpenRouter decisions API, re-run live through production `classify_content` |
| Candidate | `jina-decision-v1-nvfp4` via decisions API at a local RTX 5090 (`/v1/decisions`) |
| Judge | Hermes `profile default`, profile `aitube`, blind, A/B order randomized per item |
| Judged | only items where the two labelings differ |
| Concurrency | 4 items in flight (latencies are under that load) |
| Taxonomy | 10 categories, 16 topics |

> **Superseded.** This run predates a fix to the local server; see the rerun `jev-vs-Jina-decision-v1-local-5090--20261215T2142` for current numbers.

> **Latency caveat.** The main latency table was measured with 4 items in flight, which queues requests on the local server's single GPU (p50 4.0 s). Measured one request at a time on 50 items spread across the sample: Jev p50 153 ms (mean 163, p90 219, max 330); the local 5090 p50 1,400 ms (mean 1,402, p90 1,413, max 1,506). the local server's time is nearly constant whatever the input length, which suggests a fixed per-request cost in the server rather than prompt processing.

> Two items originally failed on the local 5090 with a message-less connection error that the first version of the script recorded as an empty answer; they were re-run individually (both models then agreed on both) before this report was built.

## Headline

- **Both models answered** on 1000 of 1000 items (Jev failed 0, Jina decision v1 (local 5090, before fix) failed 0).
- **Same category:** 918 / 1000 (91.8%). **Same category and topic:** 841 (84.1%).
- **Judge on the 159 disagreements it ruled on:** Jina decision v1 (local 5090, before fix) better 57 (35.8%), Jev better 101 (63.5%), tie 1 (0.6%).
  - Different category: Jina decision v1 (local 5090, before fix) 26, Jev 55, tie 1 (of 82).
  - Same category, different topic: Jina decision v1 (local 5090, before fix) 31, Jev 46, tie 0 (of 77).
- **Jina decision v1 (local 5090, before fix) at least as good as Jev** (identical, judged better, or tie): 899 / 1000 (89.9%).
- **Judged acceptable** on disputed items (159): Jev 84.9%, Jina decision v1 (local 5090, before fix) 66.7%.

## Latency (ms)

| | n | mean | p50 | p90 | p99 | max |
|---|---|---|---|---|---|---|
| Jev | 1000 | 179 | 161 | 246 | 393 | 1,444 |
| Jina decision v1 (local 5090, before fix) | 1000 | 4,257 | 4,022 | 5,363 | 5,410 | 5,417 |
| Hermes judge | 159 | 6,433 | 6,395 | 8,242 | 13,457 | 14,059 |

Per item, Jina decision v1 (local 5090, before fix) minus Jev: median +3,884 ms; Jina decision v1 (local 5090, before fix) was faster on 0 of 1000 items (0.0%).

## By Jev's category

| Jev category | items | same category | same cat + topic | Jina decision v1 (local 5090, before fix) better | Jev better | tie |
|---|---|---|---|---|---|---|
| Tabletop RPG | 60 | 100.0% | 100.0% | 0 | 0 | 0 |
| AI and Software | 572 | 96.7% | 83.2% | 32 | 64 | 0 |
| Gadgets and Technology | 60 | 95.0% | 95.0% | 0 | 3 | 0 |
| News | 93 | 81.7% | 81.7% | 9 | 8 | 0 |
| Humor | 19 | 78.9% | 78.9% | 0 | 3 | 1 |
| Science Fiction and Fantasy | 82 | 84.1% | 84.1% | 2 | 11 | 0 |
| Film and Video | 16 | 81.2% | 81.2% | 2 | 1 | 0 |
| Lifestyle | 54 | 66.7% | 66.7% | 10 | 8 | 0 |
| Visual Effects | 18 | 83.3% | 83.3% | 2 | 1 | 0 |
| History | 26 | 92.3% | 92.3% | 0 | 2 | 0 |

## Confusion matrix

Rows: Jev's category. Columns: Jina decision v1 (local 5090, before fix)'s category.

| Jev \ cand | TR | AAS | GAT | N | Hum | SFAF | FAV | L | VE | His |
|---|---|---|---|---|---|---|---|---|---|---|
| Tabletop RPG | **60** | · | · | · | · | · | · | · | · | · |
| AI and Software | · | **553** | 14 | 1 | · | · | 3 | · | 1 | · |
| Gadgets and Technology | · | · | **57** | 1 | · | · | · | 2 | · | · |
| News | · | 10 | 3 | **76** | · | · | 3 | · | · | 1 |
| Humor | · | 1 | · | 1 | **15** | · | 1 | 1 | · | · |
| Science Fiction and Fantasy | 5 | · | 3 | 1 | · | **69** | 3 | · | 1 | · |
| Film and Video | · | 2 | · | · | · | · | **13** | 1 | · | · |
| Lifestyle | · | 1 | 3 | 7 | · | · | 5 | **36** | 1 | 1 |
| Visual Effects | · | 1 | · | 2 | · | · | · | · | **15** | · |
| History | · | · | · | · | · | · | 2 | · | · | **24** |

TR = Tabletop RPG, AAS = AI and Software, GAT = Gadgets and Technology, N = News, Hum = Humor, SFAF = Science Fiction and Fantasy, FAV = Film and Video, L = Lifestyle, VE = Visual Effects, His = History

## Topics

Where both picked a category that has topics (553 items), they chose the same topic 476 times (86.1%).

Most common topic disagreements:

| Jev topic | Jina decision v1 (local 5090, before fix) topic | items |
|---|---|---|
| Search, RAG & Vector DBs | Software Engineering & DevOps | 9 |
| Coding Agents & Software Factories | Agents & Harness Engineering | 8 |
| Coding Agents & Software Factories | AI News & Launches | 5 |
| Software Engineering & DevOps | Coding Agents & Software Factories | 5 |
| AI News & Launches | Models, Training & Research | 5 |
| Generative Media | AI News & Launches | 3 |
| AI News & Launches | Security & AI Safety | 3 |
| Coding Agents & Software Factories | Models, Training & Research | 3 |
| Memory & Context Engineering | Agents & Harness Engineering | 3 |
| Automation & No-Code AI | Agents & Harness Engineering | 2 |
| Security & AI Safety | AI News & Launches | 2 |
| Evals & Observability | Security & AI Safety | 2 |
| Models, Training & Research | Agents & Harness Engineering | 2 |
| Evals & Observability | Agents & Harness Engineering | 2 |
| Inference & GPU Infrastructure | Coding Agents & Software Factories | 1 |

## Jina decision v1 (local 5090, before fix) confidence

Its probability for the category it chose. If wins against Jev concentrate in the high buckets, the confidence could be used to choose between the two models per item.

| Confidence | items | same category as Jev | Jina decision v1 (local 5090, before fix) better | Jev better | tie |
|---|---|---|---|---|---|
| 0.95–1.00 | 634 | 99.7% | 31 | 35 | 0 |
| 0.80–0.95 | 150 | 93.3% | 3 | 19 | 0 |
| 0.50–0.80 | 153 | 70.6% | 15 | 30 | 1 |
| 0.00–0.50 | 63 | 60.3% | 8 | 17 | 0 |

## Jev stability

Jev's live answer matched the category already stored on the item 991 / 1000 times (99.1%). Differences come from Jev not being fully deterministic or from taxonomy edits since the item was first categorized.

## Disagreements

| # | Title | Jev | Jina decision v1 (local 5090, before fix) | Verdict | Judge's rationale |
|---|---|---|---|---|---|
| 1 | Fyre and Doomsday | History | Film and Video | jev | The content explores and explains the historical Fyre Festival disaster as a cautionary case study. It is not about filmmaking, video production, or film/TV criticism, so Film and Video is not reasonable. |
| 2 | Set up an Amazon S3 dataset in Kibana, with no JSON and no Dev Tools | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | The content is a technical tutorial on Kibana, Elasticsearch, S3 data federation, and cross-system querying, which fits databases and cloud software engineering. It is not primarily about search, RAG, embeddings, or vector databases. |
| 3 | Every Tudor Black Bay in One Room - A Guide to the Current Collection | Gadgets and Technology | Lifestyle | jev | The content is a detailed guide to a collection of mechanical watches, including their hardware specifications, designs, and movements. Watches are physical consumer products, making Gadgets and Technology a better fit than the broad Lifestyle category. |
| 4 | What's With All The Outages? | AI and Software / AI News & Launches | News | jev | The content is a tech-industry news roundup focused on software outages, AI product performance, Windows updates, and security issues, so AI and Software with AI News & Launches is the more specific fit. General News is too broad given the taxonomy’s dedicated software/AI category. |
| 5 | OpenAI Just Dropped GPT-6.3 Astra Persistent Mode (What Each Level Unlocks) | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | The content primarily evaluates an AI coding agent building software across different effort modes, making Coding Agents & Software Factories the more specific fit. The new launch is context, but the video is not mainly industry news or announcement commentary. |
| 6 | IN subqueries break out of the WHERE clause in ES\|QL | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | The content is specifically about ES\|QL query capabilities in Elasticsearch, which the taxonomy explicitly places under Search, RAG & Vector DBs. Software Engineering & DevOps is reasonable but less specific. |
| 7 | How a Tiny Chip Became America’s Biggest Weapon | News | AI and Software / AI News & Launches | jev | The piece is primarily current-affairs reporting on U.S.–China technology policy and semiconductor export controls, making News the stronger category. AI and Software is reasonable because NVIDIA’s AI chips are central, but AI News & Launches is less precise than the geopolitical framing. |
| 8 | Dawn of War 4 Guide: Adeptus Mechanicus - Beginner Build Order & Basics | Science Fiction and Fantasy | Tabletop RPG | jev | This is a strategy guide for a science-fiction video game, making Science Fiction and Fantasy the closer category. It is not about a tabletop role-playing game or tabletop hobby content. |
| 9 | How FAST Can You Go Until You DIE? | Lifestyle | Visual Effects | jev | The content is primarily an educational exploration of human physiology under extreme speed, making Lifestyle via its health scope the closest available category. Visual effects may illustrate the scenarios, but they are not the subject. |
| 10 | You Can't Vibe Code Your Business Rules Into Lean | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The content focuses on formal verification, software specifications, and defining business rules, which fits Software Engineering & DevOps. It is not primarily about coding agents, AI-generated code, or software factories. |
| 11 | Squadron 42 Skipped The Game Awards \| It Probably Shouldn't Have | Science Fiction and Fantasy | News | candidate | The content is current gaming-industry commentary about Squadron 42 skipping The Game Awards and its marketing strategy, making News the better fit. Its science-fiction setting is incidental rather than the subject of the discussion. |
| 12 | Don't fly a Reclaimer solo until you watch this! Star Citizen | Science Fiction and Fantasy | Tabletop RPG | jev | The content is a gameplay guide for the science-fiction video game Star Citizen, making Science Fiction and Fantasy the closest available category. It has no connection to tabletop role-playing games. |
| 13 | Introducing Point to Point \| Rivian | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content centers on Rivian's autonomous-driving system, which fits Robotics & Physical AI more specifically than general consumer hardware. Gadgets and Technology is still reasonable because the feature is demonstrated as part of a physical consumer vehicle. |
| 14 | wtf is Unhobbling & why your agent harness is holding Claude back | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | The content focuses specifically on agent-harness design, instruction overhead, and removing architectural constraints, which directly matches Agents & Harness Engineering. Coding Agents & Software Factories is also reasonable because the audit runs in Claude Code, but coding workflow is secondary to harness optimization. |
| 15 | The Chips at the Center of Everything | News | Gadgets and Technology | jev | The episode uses microchip technology to explain current US–China geopolitical tensions, national security, and Taiwan, making News the stronger category. Gadgets and Technology is still reasonable because much of the content explains semiconductor hardware and manufacturing. |
| 16 | Master 97% of Claude Duet in Under 23 Minutes | AI and Software / Automation & No-Code AI | AI and Software / Agents & Harness Engineering | jev | The content is an end-user walkthrough for configuring a proactive personal AI assistant and automating workflows, which directly fits Automation & No-Code AI. It discusses using Claude Duet rather than engineering agent loops, architectures, or harnesses. |
| 17 | Reacting to our 2026 F1 Championship table predictions | Lifestyle | News | candidate | The content discusses and analyzes the outcome of a current Formula 1 championship, making News the closest category for sports-event reporting and commentary. Lifestyle is only the fallback when no more specific category fits. |
| 18 | Nice One, Microsoft | News | AI and Software / AI News & Launches | candidate | The content is a tech-news roundup centered on AI and software-platform developments, so AI and Software with AI News & Launches is the more specific fit. General News is too broad given the taxonomy’s dedicated software/AI category. |
| 19 | Members Only Videos are a HUGE Problem on YouTube | Film and Video | AI and Software / AI News & Launches | jev | The content is commentary about YouTube’s video platform and its impact on creators and viewers, fitting Film and Video. It is not about AI or an AI-industry launch. |
| 20 | Claude just claimed 8 more unsolved Math problems... | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | jev | The video primarily reports and comments on a newsworthy claim about Claude-assisted mathematical breakthroughs, making AI News & Launches the better fit. Models, Training & Research is defensible as a broader model-capability framing, but the content is not mainly a technical examination of model architecture, training, or AI research. |
| 21 | I Tested Rivian’s New Self-Driving...Did They Finally Do It? | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content primarily evaluates Rivian’s AI-driven autonomous-driving system, and autonomous vehicles are explicitly covered by Robotics & Physical AI. Gadgets and Technology is inappropriate because the focus is the self-driving software rather than the vehicle as consumer hardware. |
| 22 | I Tried Rivian's Point to Point Autonomy: Here's What Happened | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content primarily evaluates Rivian's autonomous-driving system, which fits Robotics & Physical AI's explicit coverage of autonomous vehicles. Gadgets and Technology is reasonable because the system is embedded in a consumer vehicle, but it is less specific. |
| 23 | Rivian Gave me Access to Their Self Driving - It’s Impressive | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content specifically demonstrates and evaluates an autonomous-driving system, which the taxonomy explicitly places under Robotics & Physical AI. Gadgets and Technology is reasonable because the system is embedded in a consumer vehicle, but it is less precise. |
| 24 | My First Rivian Point To Point Ride! Incredible Progress Shown On The Hardest Route I Coul | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content focuses on Rivian’s autonomous-driving system, including its perception, driving behavior, simulation, and learning from interventions, which directly fits Robotics & Physical AI. The vehicle is the platform, but this is not primarily a consumer-hardware review. |
| 25 | AFK Engineering (Part 2): Gemini Managed Agents — Philipp Schmid, Google DeepMind | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The showcased agent performs AI code review on GitHub pull requests, making Coding Agents & Software Factories the more specific fit. Agents & Harness Engineering is also reasonable because much of the workshop covers the managed runtime, tools, sandboxing, persistent state, and credential architecture. |
| 26 | AI ruined google docs. I removed it. | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | The content primarily demonstrates using Claude as a coding assistant to build a browser extension, making Coding Agents & Software Factories the specific fit. It critiques existing Gemini integrations rather than reporting an AI launch or industry news. |
| 27 | Music Assistant is WAY More Powerful Than I Thought! | AI and Software / Automation & No-Code AI | Gadgets and Technology | jev | The content primarily covers an open-source smart-home software platform, its integrations, and automation features rather than physical consumer hardware. The Automation & No-Code AI topic is imperfect but reasonable given the platform’s smart-home automations and AI-powered features. |
| 28 | Abu Dhabi GP Driver Ratings | Lifestyle | News | candidate | The content analyzes a recent Formula 1 race, making News the closest category for current-event sports reporting. Lifestyle does not reasonably describe race results and driver-performance analysis. |
| 29 | Episode 46 \| Jenny White \| Strategic Account Director at Televerde | Lifestyle | AI and Software / AI Strategy & Forward-Deployed | jev | The episode primarily covers Jenny White’s personal career, incarceration, rehabilitation, mentorship, and Televerde’s employment model. AI is a secondary point about sales automation, not the main subject or an enterprise AI strategy discussion. |
| 30 | One Planet Cost Me 12 Ships \| Total War in Space Meets Empire at War \| Blackwatch Command  | Science Fiction and Fantasy | Tabletop RPG | jev | The content is about developing and playing a science-fiction space strategy video game, making Science Fiction and Fantasy the closer category. It has no tabletop role-playing focus, so Tabletop RPG is unreasonable. |
| 31 | Doug DeMuro Thinks The Rivian R2 is the Best EV Ever? | Gadgets and Technology | News | jev | The content is primarily a review and assessment of a physical consumer technology product, the Rivian R2 EV. Although it discusses an upcoming vehicle and market prospects, it is not mainly general current-events reporting. |
| 32 | 10 Incredible New RTS Mods You Need to Try! | Lifestyle | Film and Video | jev | The content is about RTS video-game mods, not movies, TV, filmmaking, or video production. Because the taxonomy has no general gaming category, Lifestyle is the reasonable default. |
| 33 | How Elasticsearch ES\|QL queries files on S3 without indexing | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | The content is a database/query-engine deep dive about federated S3 access and execution optimization, making Software Engineering & DevOps the stronger fit. Search, RAG & Vector DBs is still reasonable because Elasticsearch is explicitly included, though the article is not about retrieval, search, or vectors. |
| 34 | Pomelli can now turn your photos and video clips into short promo videos. | AI and Software / Generative Media | AI and Software / AI News & Launches | jev | The content announces a new AI tool, but its core subject is AI-generated and AI-edited promotional video, which fits Generative Media more specifically than the fallback news-and-launches topic. AI News & Launches remains reasonable because the piece primarily reports Pomelli's release and features. |
| 35 | The Darién Gap: The Deadliest Jungle On Earth | News | History | jev | The content primarily examines the Darién Gap as a present-day geopolitical and migration crisis, fitting general world-affairs reporting under News. Historical episodes provide background but are not the main subject, so History is too narrow. |
| 36 | A Comprehensive Guide to the Tudor Black Bay In Switzerland - Over 20 Watches Discussed | Gadgets and Technology | Lifestyle | jev | The content is an in-depth guide to a physical consumer technology product: Tudor mechanical watches. Gadgets and Technology fits more directly than the broad Lifestyle category. |
| 37 | I Invented an Instrument That PLAYS the WIND! | Science Fiction and Fantasy | Gadgets and Technology | candidate | The content primarily documents engineering, prototyping, and testing a physical wind-powered instrument, making Gadgets and Technology the stronger category. Science Fiction and Fantasy is reasonable because the invention serves fantasy-film worldbuilding, but that is the context rather than the main subject. |
| 38 | Tesla Owner Drives the 2027 BMW X5 - This Ruined Me | Lifestyle | Gadgets and Technology | candidate | The content is a detailed review of a physical consumer technology product, the 2027 BMW X5, including its features, efficiency, pricing, and driver-assistance systems. Gadgets and Technology is more specific and appropriate than the Lifestyle fallback. |
| 39 | Once in a Lifetime // Talking Heads // POMPLAMOOSE | Film and Video | Lifestyle | candidate | This is a music performance, not content about movies, TV, filmmaking, or video production. Since the taxonomy has no music category, Lifestyle is the appropriate default. |
| 40 | RivianOS 2 \| Rivian | AI and Software / AI News & Launches | Gadgets and Technology | jev | The content primarily announces a software-platform update for Rivian vehicles, not the physical vehicle hardware. AI and Software with AI News & Launches fits the product-launch framing better than Gadgets and Technology. |
| 41 | This is the actual SIZE of the BUILDING from FICTION! 😱🤯(3D Comparison) | Science Fiction and Fantasy | Visual Effects | jev | The content is about the scale of fictional buildings and structures across movies, books, and games, so Science Fiction and Fantasy best captures its subject. The use of 3D comparison is a presentation format, not evidence that the content is about visual-effects techniques. |
| 42 | Inference Engineering for Coding Agents — Philip Kiely, Baseten | AI and Software / Inference & GPU Infrastructure | AI and Software / Coding Agents & Software Factories | jev | The content uses coding agents as the workload but primarily discusses inference-system optimization: model routing, prefix caching, workload profiling, kernels, memory movement, and launch overhead. B is still reasonable because these techniques are framed specifically around coding-agent performance. |
| 43 | The End of the Cybertruck, a Culture War on Wheels | News | Gadgets and Technology | candidate | The piece is primarily a retrospective on a physical technology product—its design, performance, sales, and failure—so Gadgets and Technology is the closer fit. News is still reasonable because it is framed around the current discontinuation announcement and the vehicle’s political significance. |
| 44 | Dario is at it again... | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | candidate | The content centers on AI safety, governance, recursive self-improvement risks, and proposed limits on frontier-model development, making Security & AI Safety the more specific topic. AI News & Launches is reasonable because it comments on a new essay and Anthropic announcement, but those are vehicles for a safety-policy discussion. |
| 45 | Reaction to Abu Dhabi GP qualifying | News | Film and Video | jev | The content reports and analyzes a current Formula 1 qualifying event, so News is the best available category. Film and Video concerns film, TV, filmmaking, or video production, not sports commentary merely delivered as a video. |
| 46 | Judgement Is the Last Job — Ishaan Dey, Google DeepMind | AI and Software / Agents & Harness Engineering | AI and Software / AI Strategy & Forward-Deployed | candidate | The content primarily presents AI product strategy and design lessons about adapting to model progress, platform extensibility, and preserving human judgment. Agent swarms, plugins, and interfaces are supporting examples, making B reasonable but less precise. |
| 47 | I hacked Alexa!!! NO MORE ADs | AI and Software / Automation & No-Code AI | Gadgets and Technology | candidate | The content is primarily a consumer-device modification for an Amazon Echo Show, making Gadgets and Technology the better fit. Home Assistant automation is involved, but AI is incidental and does not justify the Automation & No-Code AI topic. |
| 48 | Jesse Eisenberg Is Trying to Be Good, but Fame Keeps Getting in the Way | Lifestyle | Film and Video | candidate | The content is primarily an interview with an actor-writer-director framed around his film, acting career, and the psychological effects of inhabiting roles, so Film and Video is the stronger category. Lifestyle is still reasonable because much of the discussion concerns his anxiety, identity, guilt, trauma, and personal experiences. |
| 49 | Uh... Is Encryption Broken Now? | News | AI and Software / Security & AI Safety | candidate | The content centers on cryptographic security, post-quantum encryption, alleged AI attacks on RSA, and related security research, which directly fits Security & AI Safety. Although presented as current tech news, the taxonomy’s specific subject category is a better match than general News. |
| 50 | Purging The Witch Wood of Godless Horrors \| BODYCAM | Science Fiction and Fantasy | Film and Video | jev | The content centers on gameplay in a supernatural horror/fantasy setting involving witches, curses, and monsters, making Science Fiction and Fantasy the closer fit. Film and Video covers film, TV, criticism, or production rather than video-game gameplay generally. |
| 51 | I tried Amazon's new open-weight model... can it beat China? | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | The content reviews and compares a specific coding model’s capabilities, benchmarks, architecture-scale implications, and task performance, which fits Models, Training & Research more specifically. AI News & Launches is still reasonable because the review is framed around Amazon’s new model release and its industry positioning. |
| 52 | Portal 2's Source Code Leaked (and it's hilarious) | Humor | AI and Software / Software Engineering & DevOps | jev | The content’s primary purpose is comedic—showcasing and ranking hilarious developer comments—so Humor is the stronger label. Software Engineering & DevOps is also reasonable because the humor centers on source code, technical debt, and developer culture. |
| 53 | These FREE AI Tools are INSANE \| FREE & LOCAL #1 | AI and Software / Generative Media | AI and Software / AI News & Launches | jev | The episode specifically showcases generative image, 3D, voice-cloning, video, and VFX tools, making Generative Media the stronger topical fit. AI News & Launches is also reasonable because it is presented as a news-style roundup of new tools. |
| 54 | Try Pillowfort, an experimental game creation tool built with game creators | AI and Software / Software Engineering & DevOps | AI and Software / AI News & Launches | candidate | The content is a product announcement for an experimental Google Labs game-creation tool, making AI News & Launches the closer topic. It does not substantially discuss programming, engineering practices, infrastructure, or DevOps. |
| 55 | I Built a Fully Local JARVIS That Runs My Software Factory (Here's How) | AI and Software / Voice AI | AI and Software / Coding Agents & Software Factories | jev | The main subject is a fully local voice assistant and its speech-to-text, turn-taking, reasoning, and text-to-speech pipeline; the software factory is a major application it controls. Coding Agents & Software Factories is still reasonable because the factory workflow and autonomous coding tasks receive substantial coverage. |
| 56 | Build a Coding Agent Harness From an Empty Loop — Tejas Kumar, IBM | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | The content primarily teaches agent-loop architecture and harness engineering—tools, permissions, budgets, context management, and task phases—using a coding agent as the implementation. Coding Agents is reasonable but less precise because software generation itself is not the main focus. |
| 57 | M-M-Max Headroom Showed Us The Future | Science Fiction and Fantasy | Film and Video | jev | The retrospective centers on a science-fiction television character and his prescience about AI-mediated culture, making Science Fiction and Fantasy the more specific fit. Film and Video remains reasonable because it also examines television history, production, and practical effects. |
| 58 | From 52k to 112k log lines/s: 3 settings and logsdb_columnar in Elasticsearch | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | The content focuses on Elasticsearch configuration, log-ingestion performance, storage, and CPU efficiency, making Software Engineering & DevOps the stronger fit. Search, RAG & Vector DBs is reasonable because Elasticsearch and inverted indexing are central, but search and retrieval are not the primary focus. |
| 59 | The Anthropic Situation | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | jev | The content analyzes Claude’s trained behavior, instruction overriding, safety responses, and alleged performance sabotage, making Models, Training & Research the more specific fit. AI News & Launches is still reasonable because the video frames this as commentary on a current Anthropic controversy. |
| 60 | Nemotron-Labs-Image-30B-A3B - Autoregressive Images | AI and Software / Models, Training & Research | AI and Software / Generative Media | jev | The content primarily analyzes the model’s architecture, tokenization method, mathematical codebook, and capabilities, making Models, Training & Research the stronger fit. Generative Media is also reasonable because the model generates images and its outputs are demonstrated. |
| 61 | I didn't expect this from Amazon | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | The content primarily evaluates a specific model’s capabilities, benchmarks, pricing, speed, and practical task performance, which directly matches Models, Training & Research rather than general launch reporting. |
| 62 | Our 2026 Abu Dhabi GP predictions | Lifestyle | Film and Video | jev | The content is about Formula 1 race predictions, not movies, television, filmmaking, or video production. With no sports category available, Lifestyle is the taxonomy’s reasonable default. |
| 63 | Laravel Rust Has Landed And It's Fast (Explained in 5 minutes) | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The primary subject is Laravel’s Rust implementation, including framework performance, type safety, async concurrency, and infrastructure efficiency, so Software Engineering & DevOps fits best. Coding agents are a substantial secondary angle because an AI agent reportedly performed much of the development, making A reasonable but less precise. |
| 64 | Anthropic just cracked Internet Encryption | AI and Software / Security & AI Safety | AI and Software / AI News & Launches | jev | The content centers on a purported cryptographic vulnerability and its implications for internet security, making Security & AI Safety the more specific fit. AI News & Launches is reasonable because the video reports and speculates on an emerging Anthropic-related development. |
| 65 | Is it finally over? | News | Gadgets and Technology | jev | This is primarily a roundup of current technology-industry news, so News fits better. Gadgets and Technology is still reasonable because the lead stories concern RAM, NAND, GPUs, and mobile chips, but it is not chiefly a hardware review or product-focused piece. |
| 66 | The biggest launch in gaming history has one major flaw... | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The content is primarily about reverse engineering, static recompilation, shader translation, and porting console software to PC. Claude assisted the developer, but coding agents are incidental rather than the main subject. |
| 67 | 430 - Exploring the World of Warcraft (Preview) | Science Fiction and Fantasy | Tabletop RPG | jev | The episode is primarily a historical and cultural deep dive into Warcraft as a fantasy media franchise. Its discussion of ideas gamemasters can borrow makes Tabletop RPG reasonable, but that is a secondary framing. |
| 68 | The Claude sabotage drama is getting weird | AI and Software / Evals & Observability | AI and Software / Security & AI Safety | jev | The content primarily analyzes controlled evaluations, benchmark results, reruns, and a timeout confound affecting Claude Code's measured performance, making Evals & Observability the stronger fit. Security & AI Safety remains reasonable because the alleged sandbagging concerns alignment and deceptive behavior. |
| 69 | I am One Failure Away From Data Loss | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | The content centers on NAS software configuration, peer-to-peer backups, TrueNAS/HexOS, and data-protection practices, making Software Engineering & DevOps the stronger fit. Gadgets and Technology remains reasonable because the tutorial involves building and using physical NAS hardware. |
| 70 | SaltEMike Reacts to The Community's Reaction to Player Trading Hubs...It's BAD... | Science Fiction and Fantasy | Tabletop RPG | jev | The content discusses the economy of Star Citizen, a science-fiction video game, so Science Fiction and Fantasy is the closer category. It has no connection to tabletop role-playing games or their adjacent hobbies. |
| 71 | 94% Fewer Tokens? I Tested Gortex With Claude Code | AI and Software / Search, RAG & Vector DBs | AI and Software / Coding Agents & Software Factories | candidate | The content primarily demonstrates a code-understanding tool used with Claude Code to improve an AI coding agent’s workflow and token efficiency, making Coding Agents & Software Factories the stronger topic. Search, RAG & Vector DBs is reasonable because Gortex retrieves code context through a knowledge graph, but retrieval is secondary to its coding-agent use case. |
| 72 | Pedro Pascal’s Life Began With a Rupture. He’s Still Coming to Terms With It. | Lifestyle | Film and Video | jev | The content is primarily a personal-life interview about Pascal’s family history, trauma, identity, and healing, with his acting career and film serving as context rather than the central subject. |
| 73 | you need to try Nod RIGHT NOW!! (n8n's open-source AI agent) | AI and Software / Security & AI Safety | AI and Software / Agents & Harness Engineering | jev | The content reviews an AI agent, so A is reasonable, but its central focus is Nod’s security architecture, credential isolation, prompt-injection resistance, and adversarial testing, making Security & AI Safety the more precise topic. |
| 74 | Paradropping Into a Nightmare \| Arma 3 | History | Film and Video | jev | The content is Arma 3 gameplay built around a D-Day scenario, so History at least reflects its central setting; Film and Video does not fit merely because the gameplay was published as a video. Neither is fully reasonable because the taxonomy lacks a video-gaming category and the content is not primarily historical exploration. |
| 75 | How to Make Pro-Level AI Animation (Complete Guide) | AI and Software / Generative Media | Visual Effects | jev | The content is specifically a workflow guide for AI-generated 2D animation using generative video and image tools, which directly matches AI and Software / Generative Media. Visual Effects is adjacent but less accurate because the focus is AI animation production rather than VFX, compositing, or conventional 3D rendering. |
| 76 | The wild world of tech in 2027... | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | candidate | The content is a broad, commentary-driven roundup of predicted software and AI industry trends, making AI News & Launches the better fit. Coding Agents & Software Factories is reasonable because AI-generated code and changing developer workflows are major themes, but it is too narrow for the overall piece. |
| 77 | Why Cloudflare Became a Neolab — Michelle Chen, Cloudflare | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Inference & GPU Infrastructure | jev | The content primarily presents Cloudflare’s strategic pivot from edge inference provider to model developer, making AI Strategy & Forward-Deployed the stronger fit. Inference infrastructure is still reasonable because model serving, latency, and Cloudflare’s distributed platform are central to that story. |
| 78 | From Wirecutter: Don’t let Inflated Prices Ruin your Black Friday | Lifestyle | Gadgets and Technology | jev | The content is general consumer-shopping and budgeting advice about identifying genuine Black Friday discounts, so Lifestyle is the best fit. It is not specifically focused on consumer electronics or physical tech products. |
| 79 | Execution Is Free. How Ambitious Are You? — Jason Liu, OpenAI | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI News & Launches | jev | The content is strategic commentary on how professionals should adapt their work, judgment, and ambition when AI lowers execution costs. It is not primarily reporting an AI product launch, company announcement, or industry news. |
| 80 | This Might Be The Coolest Feature in Alpha 5.0 PTU (Currently Disabled) | Science Fiction and Fantasy | Gadgets and Technology | jev | The content primarily covers a new feature in Star Citizen, a science-fiction video game, while peripherals are discussed mainly as integrations with that game. It is not chiefly a review or discussion of consumer hardware. |
| 81 | Don’t Let Go: My Balloon Training for the Macy’s Thanksgiving Day Parade | News | Film and Video | jev | This is timely reported feature coverage of the upcoming Macy’s Thanksgiving Day Parade and its behind-the-scenes operation. It is not about movies, television, filmmaking, or video production. |
| 82 | Math's million dollar problem is solved... and nobody knows how | AI and Software / AI News & Launches | AI and Software / Coding Agents & Software Factories | jev | The content reports and comments on a newsworthy AI-assisted mathematical-proof claim rather than focusing on coding-agent workflows or AI software production. Claude generated Lean proof code, but the subject is the disputed Riemann Hypothesis claim, not software engineering. |
| 83 | I’m Sorry for Making This - Game Mashups Explained | AI and Software / Generative Media | AI and Software / AI News & Launches | jev | The content centers on AI-generated game mashups as a creative media workflow, not an industry announcement, launch, or news roundup. Generative Media is the closer topic, though game generation is only indirectly covered by its definition. |
| 84 | Our 2026 Qatar GP predictions | Lifestyle | Film and Video | jev | The content is about Formula 1 race predictions, not movies, TV, filmmaking, or video production. With no sports category available, Lifestyle is the reasonable default. |
| 85 | 2 lines, 1 document: Pairing Elasticsearch bulk actions in Logstash | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | The content is primarily about Logstash pipeline engineering, Docker Compose, credential isolation, data transformation, and Elasticsearch bulk ingestion, making Software Engineering & DevOps the better topic. Although Elasticsearch is involved, the article is not about search, retrieval, RAG, embeddings, or vector databases. |
| 86 | No AI Slop Manifesto | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | The content focuses on AI-generated code, pull-request review, and how AI changes programming workflows, directly fitting Coding Agents & Software Factories. It discusses a manifesto rather than reporting an AI product, model launch, or general industry news. |
| 87 | Las Vegas GP Driver Ratings | Lifestyle | News | candidate | The episode analyzes a recent Formula 1 event, so News is the closest available category for current-event reporting and commentary. It is not about personal life or another defined Lifestyle subject. |
| 88 | Independent filmmakers in India bring big-screen stories to life with Google Flow. | Film and Video | AI and Software / Generative Media | candidate | The content centers on Google Flow as an AI generation tool and its use in AI-assisted filmmaking, which directly matches Generative Media. Film and Video is reasonable but less specific to the content's main technological focus. |
| 89 | Jensen is back | News | AI and Software / AI News & Launches | candidate | The content is AI-industry news and commentary centered on Nvidia, its CEO, and AI infrastructure, making AI News & Launches more specific. General News is broader but still reasonable given the corporate scandal and geopolitical angle. |
| 90 | Your Components Are Agent Tools Now (UI SDK) | AI and Software / MCP & Agent Interop | AI and Software / Agents & Harness Engineering | jev | The content centers on structured UI components and APIs designed for agent interaction, including generative UI and replacing browser clicking, which fits MCP & Agent Interop more specifically. Agents & Harness Engineering is reasonable but broader. |
| 91 | Mac Gaming is Solved But Not By Apple | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | The content is primarily about an open-source software tool, virtualization, and compatibility layers enabling PC games on macOS. The Macs provide test hardware, but the focus is software rather than a physical product review. |
| 92 | Harness Adapters - Fit Your Model to Your Harness | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | jev | The content specifically concerns adapting an AI model for coding-agent harnesses and improving its software-engineering task performance, making Coding Agents & Software Factories the more precise topic. Models, Training & Research is still reasonable because LoRA fine-tuning and reinforcement-learning methodology are substantial parts of the discussion. |
| 93 | ES\|QL Data Federation: Elasticsearch now queries data where it lives | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | The content is primarily about a non-AI data-querying and analytics feature in Elasticsearch, making Software Engineering & DevOps the stronger fit. Search, RAG & Vector DBs is still reasonable because Elasticsearch is explicitly included, but the feature is not mainly about search or retrieval. |
| 94 | How to query Amazon S3 from Elasticsearch with ES\|QL, no ingest required | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | The content is primarily about Elasticsearch database querying, S3 integration, and data federation, which fits Software Engineering & DevOps best. Search, RAG & Vector DBs is defensible because Elasticsearch is explicitly included, but the content is not focused on search or retrieval. |
| 95 | I Rebuilt the Maduro Raid in God’s Eye View | Visual Effects | News | candidate | The content primarily reports and analyzes a current geopolitical and military event; 3D reconstruction is the presentation method, not the subject. |
| 96 | Anthropic Warned Us About AI. Then It Went Public. | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | candidate | The video centers on Anthropic’s AI-risk claims, safety mission, governance, model welfare, and the tension between safety and commercial incentives, making Security & AI Safety the stronger topic. AI News & Launches is still reasonable because it frames these issues through current company developments and industry commentary. |
| 97 | How Delta Force Captured Maduro — Reconstructed in God's Eye View | Visual Effects | AI and Software / Generative Media | jev | The content centers on a 3D visual reconstruction of a military raid, fitting Visual Effects. It does not establish that the reconstruction uses generative AI, so Generative Media is unsupported. |
| 98 | We Flew a Loaded Liberator to a Star Citizen Convention | Science Fiction and Fantasy | Gadgets and Technology | jev | The content centers on gameplay and in-game spacecraft at a Star Citizen convention, making the science-fiction media category the closest fit. The VR-headset sponsorship is incidental, so Gadgets and Technology does not reasonably describe the video's main subject. |
| 99 | The “Good Guys” Just Sold Out | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | jev | The content is primarily news and commentary about Anthropic’s IPO, corporate announcements, partnerships, and public image rather than a substantive treatment of AI safety or governance. Security & AI Safety is still reasonable because ethical commitments and autonomous-weapons policies are central themes. |
| 100 | OpenAI is Cooked | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | candidate | The video is primarily commentary rebutting the prevailing reaction to recent AI models, which fits AI News & Launches. Coding-agent use is a substantial example supporting the argument, so A remains reasonable but is less representative of the main thrust. |
| 101 | I Played GTA VI at 60 FPS | AI and Software / Generative Media | Gadgets and Technology | jev | The content primarily examines AI-powered neural rendering, upscaling, and frame generation, making AI and Software with Generative Media the closer fit. Gadgets and Technology is still reasonable because the demonstration centers on consumer gaming hardware, including a PS5 and RTX 5090. |
| 102 | Anthropic Ran 1,000 AI Agents For 8 Days. Yours Still Needs The Same Thing Explained Again | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | The content concerns long-running agents, so A is reasonable, but its central focus is structuring, centralizing, and updating the context and instructions agents use. That makes Memory & Context Engineering the more precise topic. |
| 103 | The only software that didn’t break this week... | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The content is primarily a technical overview of the Solid 2.0 web framework and its async programming model, so Software Engineering & DevOps is the stronger topic. AI-agent-readable errors and coding-agent support are secondary framework features, not the main subject. |
| 104 | What it takes to set intelligence free — Fabian Hedin, Lovable | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The architecture focuses on durable runtimes, sandboxes, and orchestration, making A reasonable, but these systems are specifically designed to enable long-running agents that generate and verify software, so the more specific Coding Agents & Software Factories topic is better. |
| 105 | ‘Did A.I. Break the Internet?’ and Other Things We’ve Worried About This Week | AI and Software / Security & AI Safety | AI and Software / AI News & Launches | jev | The content focuses on vulnerabilities, security patches, technical debt, and outages linked to AI-accelerated bug discovery, fitting Security & AI Safety. It is current reporting, but not primarily about AI product launches, company announcements, or general AI-industry news. |
| 106 | Post-Training Gemini 4 for Real Engineering Work — Melvin Johnson, Google DeepMind | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | candidate | The talk centers on post-training Gemini 4 through reinforcement learning, harder task data, grading signals, and anti-reward-hacking measures, making Models, Training & Research the stronger fit. Coding agents are the application domain, so A remains reasonable. |
| 107 | you need to learn Git RIGHT NOW!! | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The content is primarily a hands-on Git and GitHub fundamentals tutorial, which fits non-AI software development and developer tooling. AI agents frame the motivation, but the material is not mainly about coding agents or AI-driven development workflows. |
| 108 | Prescale the search tier ahead of traffic with Minimum Search VCUs for Elasticsearch Serve | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | The content is specifically about provisioning Elasticsearch search capacity, and the taxonomy explicitly places Elasticsearch under Search, RAG & Vector DBs. Software Engineering & DevOps is also reasonable because the article focuses on cloud capacity and autoscaling operations, but it is less specific. |
| 109 | Our 2026 Las Vegas GP predictions | Lifestyle | News | candidate | The episode is current sports-event analysis and prediction, making News the closest available category. Lifestyle is a fallback, but this content is not about personal life, health, travel, or general vlogging. |
| 110 | Google Just Released Something To Fix AI Agent's Biggest Problem | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The content specifically addresses Claude Code and techniques for improving coding-agent reliability, so the more specific Coding Agents & Software Factories topic is the better fit. Agents & Harness Engineering is still reasonable because it discusses agent behavior, rules, and skills. |
| 111 | Tesla “Hater” Uses Full Self-Driving for a Month | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content primarily evaluates Tesla's AI-driven autonomous-driving system, which fits Robotics & Physical AI more specifically than general consumer hardware. Gadgets and Technology remains reasonable because it is a consumer-focused Tesla feature review, but it is less precise. |
| 112 | People Are Super Weird About The Moon (And Always Have Been) | Lifestyle | History | jev | The content primarily examines a health and human-behavior myth using scientific studies and cognitive bias, not historical events. Lifestyle is the taxonomy’s best available fit and default when no more specific category applies. |
| 113 | I love you so jevving much — Diogo Almeida, TypeSafe AI | AI and Software / Models, Training & Research | AI and Software / Agents & Harness Engineering | candidate | The central focus is engineering reliable autonomous agents and machine-native AI systems beyond chatbots, making Agents & Harness Engineering the stronger fit. Models, Training & Research is still reasonable because the argument substantially discusses RLHF and how model training affects reliability. |
| 114 | The Ultraviolent, Wildly Successful, Uniquely American Phenomenon of Grand Theft Auto: 13  | News | Film and Video | jev | The content is current entertainment-industry reporting and analysis tied to GTA VI’s anticipated release, so News is the best available category. Film and Video excludes video games and is therefore not a reasonable fit. |
| 115 | Hack ANYTHING | AI and Software / Coding Agents & Software Factories | AI and Software / Security & AI Safety | jev | The content primarily demonstrates ChatGPT generating and modifying code, patching integrations, and automating developer work, making Coding Agents & Software Factories the stronger topic. Security & AI Safety is reasonable because it involves AI-assisted hacking and protocol reverse engineering, but security is not the main focus. |
| 116 | What will Nvidia do now? | Humor | News | jev | The central Nvidia scandal is presented as fabricated satire, making comedy the content’s primary purpose despite its tech-news format and references to real industry stories. |
| 117 | Building strong safety evaluations | AI and Software / Evals & Observability | AI and Software / Security & AI Safety | jev | The content is primarily about evaluation methodology, LLM graders, reproducibility, and reliability, which directly matches Evals & Observability. Security & AI Safety is also reasonable because the evaluations concern harmful model behavior, but it is less precise. |
| 118 | Nvidia just got caught with its pants down... | News | AI and Software / AI News & Launches | candidate | The content reports a leadership scandal involving Nvidia, GPU sales, and the AI industry, making AI and Software with AI News & Launches more specific than general News. News remains a reasonable broader classification. |
| 119 | What Jensen Huang’s Potential Ouster Could Mean for A.I. | News | AI and Software / AI News & Launches | candidate | The story is AI-industry news centered on Nvidia’s leadership and the consequences for AI infrastructure and U.S. AI dominance, making AI News & Launches more specific. General News is reasonable but less precise. |
| 120 | No pipeline, no second copy: Querying Amazon S3 from Elasticsearch with ES\|QL | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | The content is primarily about Elasticsearch data federation, cloud authentication, and zero-ETL data architecture, which fits Software Engineering & DevOps better. Search, RAG & Vector DBs is still reasonable because Elasticsearch is explicitly within that topic, but the content is not focused on retrieval, RAG, embeddings, or search. |
| 121 | Fine-grained authorization for Elasticsearch RAG with SpiceDB | AI and Software / Search, RAG & Vector DBs | AI and Software / Security & AI Safety | candidate | The article’s primary subject is authorization and access control for securing a RAG pipeline, making Security & AI Safety the stronger topic. Search, RAG & Vector DBs is still reasonable because the security design is specifically implemented around Elasticsearch retrieval. |
| 122 | São Paulo GP Driver Ratings | Lifestyle | News | candidate | The content analyzes driver performances in a recent Formula 1 race, making News the closest available category for current-event sports commentary. Lifestyle does not reasonably describe the subject. |
| 123 | Pizza Pineapple Pineapple Pizza | Humor | Lifestyle | jev | The pineapple-pizza story is primarily a vehicle for comedic cultural commentary, making Humor the best fit. Although food is the subject, this is not chiefly food or personal-lifestyle content. |
| 124 | Your Agent Hates Your CLI - Ayush Bhardwaj, Allos AI | AI and Software / Coding Agents & Software Factories | AI and Software / MCP & Agent Interop | candidate | The central focus is designing CLI tools and outputs for effective agent interaction, which directly matches MCP & Agent Interop’s coverage of CLIs for agents. Coding agents provide the setting, so A is reasonable but less precise. |
| 125 | Gemini 4 Carbon is Live! | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | jev | The content primarily covers a newly launched Gemini model, its availability, pricing, capabilities, and comparisons, so AI News & Launches is the strongest fit. Models, Training & Research is also reasonable because it discusses model performance and benchmark results, but it is less central than the launch coverage. |
| 126 | US vs China: Who Is Actually Winning The Chip War? (Jensen Huang Scandal) | News | AI and Software / AI News & Launches | candidate | The content is current-affairs reporting, but its central subject is NVIDIA AI-chip access and its impact on AI development, making AI and Software the more specific category. AI News & Launches is reasonable because the piece is primarily news commentary rather than a technical infrastructure deep dive. |
| 127 | The Jensen Huang Affair | News | AI and Software / AI News & Launches | jev | The core subject is a current geopolitical and corporate scandal involving alleged espionage, export violations, and national security, so News is the stronger category. AI and Software is still reasonable because NVIDIA, AI-chip policy, and consequences for the AI industry are central, though AI News & Launches is a weaker topical fit. |
| 128 | World Records That Will Never Be Broken | Humor | Film and Video | tie | The content is an informational exploration of world records, not primarily comedy or film/video analysis or production. Both labels are equally poor; Lifestyle would be the taxonomy’s default fit. |
| 129 | Can AI Agents Beat Wall Street at Predicting Earnings? - Ashwin Paranjape, Samaya AI | AI and Software / Evals & Observability | AI and Software / Agents & Harness Engineering | jev | The content primarily evaluates AI agents against analyst baselines using controlled data access and quantitative metrics, making Evals & Observability the stronger topic. Agents & Harness Engineering is still reasonable because the point-in-time agent harness is a substantial part of the methodology. |
| 130 | Training Your Own Agent Models With RL Is Now Practical - Jason Mancuso, Modal | AI and Software / Models, Training & Research | AI and Software / Agents & Harness Engineering | jev | The content focuses primarily on training agent models with reinforcement learning, including GRPO, sampling, and distributed asynchronous training, which directly fits Models, Training & Research. Agents & Harness Engineering is reasonable because production harnesses, evals, and traces are discussed, but agent architecture and harness construction are secondary. |
| 131 | Why No One Agrees on What Their AI Tokens Cost - Pratyusha Duvvuri, Cisco | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Evals & Observability | candidate | The content centers on observability of AI token usage and costs through a dashboard, including spend attribution, trends, and forecasting, so Evals & Observability is the closer topic. AI Strategy & Forward-Deployed is reasonable because it addresses enterprise adoption and the differing needs of engineering and finance teams, but that is secondary. |
| 132 | OpenAI's GPT-6.2 PREVIEW Is INSANE! BEATS Opus 5.5 & Fable 5.5? | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | The content centers on capability and benchmark analysis of a specific model across coding, visual reasoning, computer use, and generation tasks, which directly fits Models, Training & Research. AI News & Launches is reasonable because the unreleased-model preview and stealth-testing claim provide a news framing, but it is secondary to the evaluations. |
| 133 | Engineering Agency out of the Happy Path — Matthew Jewkes, Standard Cybernetics | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Agents & Harness Engineering | jev | The content is primarily an enterprise AI implementation case study about deploying reliable automation, integrating domain experts, and reallocating expert attention, which fits AI Strategy & Forward-Deployed. Agent architecture and exception routing make B reasonable, but the focus is not chiefly on agent loops or harness design. |
| 134 | I Let My Staff Upgrade the Office (They Almost Ruined It) | Lifestyle | Gadgets and Technology | candidate | The office makeover centers substantially on physical technology products, including smart lighting, sensors, and automation controls, making Gadgets and Technology the stronger fit. Lifestyle remains reasonable because the broader format is a workplace renovation vlog involving furniture and layout changes. |
| 135 | You Use AI Every Week. Voters Just Said Not In My Backyard. | AI and Software / Inference & GPU Infrastructure | AI and Software / AI News & Launches | jev | The content centers on constraints affecting AI data-center construction, compute capacity, infrastructure investment, and industry competition, making Inference & GPU Infrastructure the more specific fit. AI News & Launches is reasonable because it comments on a current industry development, but it is less precise. |
| 136 | How Financial Planners With Zero Coding Experience Built Their Own Agents - Matt Ragone, R | AI and Software / Automation & No-Code AI | AI and Software / Agents & Harness Engineering | jev | The content centers on non-technical professionals using a no-code framework to automate business workflows, making Automation & No-Code AI the stronger fit. Agents & Harness Engineering is reasonable but less precise because the discussion is not primarily about technical agent architectures or harness design. |
| 137 | Your Company Has No Model of Itself. Agents Can Build One - Joao Wenzel, Citadel Securitie | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | The content centers on institutional memory and continuously maintaining an agent's contextual model of a company from diverse evidence, fitting Memory & Context Engineering most specifically. Agents & Harness Engineering is reasonable because it describes an agentic system architecture, but that is secondary to the memory/context layer. |
| 138 | Did Claude Just Fix AI Overfitting? (OPAL) | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | candidate | The content primarily examines a model-training method, optimizer behavior, overfitting, and experimental results, making Models, Training & Research the stronger topic. Coding Agents is reasonable because Claude rewrites optimizer code during training, but that is the mechanism rather than the main subject. |
| 139 | Weekend game dev with an agent swarm | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | The central focus is coordinating a parallel swarm of implementer, tester, and orchestrator agents through a kanban-based harness, making Agents & Harness Engineering the more precise topic. Coding Agents & Software Factories is also reasonable because the agents collectively built a complete software project. |
| 140 | Adding Draw Steel NPC decisions with Jev | AI and Software / Evals & Observability | AI and Software / Agents & Harness Engineering | jev | The content primarily evaluates and benchmarks Jev against Claude Haiku for accuracy, latency, cost, and reliability, making Evals & Observability the stronger fit. Agents & Harness Engineering is reasonable because the classifier is integrated into an NPC chatbot harness, but that is secondary to the evaluation focus. |
| 141 | The components of agent memory | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | The content specifically focuses on agent memory architecture, consolidation, retrieval, salience, and offline organization, directly matching Memory & Context Engineering. Agents & Harness Engineering is broadly reasonable but less precise. |
| 142 | How to Remove Music from Your AI Videos (Easy Tutorial) | AI and Software / Generative Media | Film and Video | jev | The tutorial centers on an AI audio-isolation tool used in an AI filmmaking workflow, making AI and Software / Generative Media the more specific fit. Film and Video is still reasonable because the practical task is video post-production and applies to ordinary footage. |
| 143 | The New Cinematic AI Film Workflow (What Actually Works) | AI and Software / Generative Media | Film and Video | jev | The content specifically centers on an AI-generated filmmaking workflow using generative image/video tools, making AI and Software with Generative Media the most precise fit. Film and Video is reasonable but less specific because the taxonomy explicitly places AI filmmaking and creative generation workflows under Generative Media. |
| 144 | The Future of Video Production is Here! | AI and Software / Generative Media | Film and Video | jev | The content is primarily a tutorial and comparison of AI video-generation tools for producing realistic synthetic studio footage, which directly fits AI and Software's Generative Media topic. Video production is the application, but Film and Video is less accurate because the workflow centers on generative AI. |
| 145 | What did Baudrillard think about The Matrix? | Science Fiction and Fantasy | Film and Video | jev | The content analyzes the philosophy of The Matrix, a science-fiction film, so the more specific Science Fiction and Fantasy category applies. Film and Video is reserved for film commentary that is not specifically science fiction or fantasy. |
| 146 | “Tesla Hater” Finally Tries Full Self Driving | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content primarily evaluates Tesla’s AI-based autonomous-driving system, and the Robotics & Physical AI topic explicitly includes autonomous vehicles. Gadgets and Technology is less suitable because the focus is FSD software and driving behavior rather than the car as consumer hardware. |
| 147 | Opus 5.5 Designed This Robot. I Just Built It. (And It WORKS!) | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content centers on an AI-designed physical robot and demonstrates Claude generating its mechanical design, firmware, and vision system, directly fitting Robotics & Physical AI. Gadgets and Technology is reasonable because it is also a hands-on hardware build, but it is less specific. |
| 148 | TypeScript Got Ported To Rust... And It's 3x Faster Than Go | AI and Software / Coding Agents & Software Factories | AI and Software / Software Engineering & DevOps | candidate | The content is primarily about a Rust port of the TypeScript compiler, its compatibility, architecture, and performance benchmarks. AI coding agents were used to build it, but that is a supporting detail rather than the main subject. |
| 149 | No AI, No Search | News | AI and Software / AI News & Launches | candidate | This is a technology-industry news roundup focused on AI, search, browsers, cybersecurity, and software platforms, so AI and Software is more specific than general News. AI News & Launches is reasonable because the presentation is primarily news reporting and commentary rather than a technical deep dive. |
| 150 | Our Smaller Model Beat Opus on Finance Tasks - Alexander Shevchenko, Ramp | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Models, Training & Research | candidate | The content primarily presents applied model research, including domain post-training, capability comparisons, and context-compression techniques, making Models, Training & Research the stronger fit. AI Strategy & Forward-Deployed is still reasonable because Ramp’s research investment and production deployment strategy frame the technical work. |
| 151 | Our 2026 Brazil GP predictions | Lifestyle | News | candidate | The episode is timely sports reporting and commentary about an upcoming Formula 1 race, making News the closest taxonomy fit. Lifestyle is only a fallback and does not reasonably describe the content. |
| 152 | Without Caching, Your AI Agent Costs 10x More - George Cameron, Artificial Analysis | AI and Software / Inference & GPU Infrastructure | AI and Software / Agents & Harness Engineering | jev | The content primarily analyzes inference economics, including token costs, prompt caching, model selection, and cost optimization. Agent step count is relevant, so B is reasonable, but agent architecture or harness design is not the main focus. |
| 153 | Mexico GP Driver Ratings | Lifestyle | News | candidate | The content analyzes a recent Formula 1 Grand Prix and rates drivers’ performances, making it sports event reporting/commentary best covered by News. Lifestyle does not reasonably describe motorsport analysis. |
| 154 | Your AI Agents Shouldn't Care Where They Run - Nikhil Harithas, Factory | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | The content uses a coding agent as its case study, but its main subject is agent runtime and harness architecture: compute gateways, relays, identity, lifecycle management, and portable execution. A remains reasonable because Droid is specifically a coding agent. |
| 155 | Time for a Rebrand | News | AI and Software / AI News & Launches | candidate | This is primarily a software and AI industry news roundup, including OpenAI, Claude, DirectX, Android security, and cyberattacks. The AI News & Launches topic is somewhat broad for the mixed-tech coverage but is more accurate than general News. |
| 156 | Florida Learjet Crash - Second by Second 3D Replay with ATC audio \| God's Eye View | Visual Effects | News | candidate | The content reports and reconstructs a recent real-world aviation disaster; 3D visualization is the presentation method, not the subject. It does not focus on visual-effects techniques, animation, or rendering. |
| 157 | How our agent skills research, build, and test a complete Elastic integration | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | The content primarily describes a coordinator orchestrating specialist agents through research, coding, testing, review, and context handoffs, which best fits Agents & Harness Engineering. Coding Agents & Software Factories is also reasonable because the agents produce and validate a complete software integration, but it is less specific to the workflow architecture emphasized. |
| 158 | Debug a Slow Node.js App with OpenTelemetry, Elastic and AI | AI and Software / Software Engineering & DevOps | AI and Software / Evals & Observability | candidate | The content centers on instrumenting and tracing a Node.js app with OpenTelemetry and Elastic Observability to diagnose performance and failures, directly matching Evals & Observability. Software Engineering & DevOps is reasonable but less specific. |
| 159 | I Don't Fear AI Slop. I Fear Untold Stories - Zack Proser, WorkOS | AI and Software / Automation & No-Code AI | AI and Software / AI News & Launches | jev | The content centers on an AI-powered Slack workflow that automates drafting and helps non-writers produce publishable content while retaining human review, fitting Automation & No-Code AI. It is not primarily news or launch commentary. |

## Every item

<details><summary>All 1000 items (Jev and Jina decision v1 (local 5090, before fix) labelings, verdict, latency)</summary>

| # | Title | Type | Jev | Jina decision v1 (local 5090, before fix) | Verdict | Jev ms | Jina decision v1 (local 5090, before fix) ms |
|---|---|---|---|---|---|---|---|
| 1 | Our Agents Shipped 6,000 PRs. Now They Build Features — Alex Lebedev, PostHog | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 305 | 4,963 |
| 2 | Introducing Lyria 4 in Google Flow Music | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 259 | 2,553 |
| 3 | A more helpful creative agent in Google Flow | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 234 | 1,276 |
| 4 | Fyre and Doomsday | video | History | Film and Video | jev | 225 | 3,842 |
| 5 | Look at Me. I Am The ISP Now | video | Gadgets and Technology | Gadgets and Technology | same | 158 | 4,813 |
| 6 | Who Actually Runs a D&D Game? | video | Tabletop RPG | Tabletop RPG | same | 145 | 4,838 |
| 7 | I Tested ChatGPT's Skydive. What You Need to Know. | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 159 | 3,695 |
| 8 | Mothership Has a Ship Problem | video | Tabletop RPG | Tabletop RPG | same | 223 | 3,622 |
| 9 | Ideogram 4.6 & Ming Image 0.2 in ComfyUI \| 13 Design Workflows (Ep47) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 155 | 3,681 |
| 10 | GitHub's #1 Trending Repo Just Changed How To Make 3D Models | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 170 | 3,633 |
| 11 | Set up an Amazon S3 dataset in Kibana, with no JSON and no Dev Tools | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 189 | 4,178 |
| 12 | Every Tudor Black Bay in One Room - A Guide to the Current Collection | video | Gadgets and Technology | Lifestyle | jev | 251 | 4,856 |
| 13 | Why The AI Your Company Gave You Feels So Bad. | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 147 | 4,942 |
| 14 | Warning: This Pull Request Contains Graphic Content — Stephen Chin & Cassandra Chin | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 156 | 4,931 |
| 15 | The Toll of E.P.A. Rollbacks in One Texas Town | podcast_episode | News | News | same | 194 | 2,355 |
| 16 | What xQc Gets Right About AI | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 153 | 2,402 |
| 17 | DeepSeek V4.1 Flash is INSANE, OpenAI Skydive Solved Computer Use, Kling 4.5 & Grok 4.8! A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 172 | 2,377 |
| 18 | GPT 6.3 Astra just mogged everyone | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 154 | 3,542 |
| 19 | Our Most Worn Watches of the Year for 2026 (Over 40 Creators Featured) | video | Lifestyle | Lifestyle | same | 149 | 3,870 |
| 20 | What's With All The Outages? | video | AI and Software / AI News & Launches | News | jev | 153 | 4,984 |
| 21 | Multiplayer Software Factories — Patrick Debois, Tessl | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 166 | 4,958 |
| 22 | OpenAI Just Dropped GPT-6.3 Astra Persistent Mode (What Each Level Unlocks) | video | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | 123 | 5,030 |
| 23 | I Cancelled Every Cloud Subscription | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 145 | 4,987 |
| 24 | Watergate: Nixon Realises He is Completely Screwed | video | History | History | same | 202 | 3,657 |
| 25 | Did GPT 6.3 Astra just save OpenAI? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 205 | 2,374 |
| 26 | I'm Begging You to Start This AI Business in 2027 | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 130 | 3,256 |
| 27 | DLL Search Order Hijacking Explained with a Real Attack on Our EDR | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 125 | 3,760 |
| 28 | The Creepiest Phone Calls Ever Recorded | video | History | History | same | 165 | 3,702 |
| 29 | IN subqueries break out of the WHERE clause in ES\|QL | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | 174 | 3,696 |
| 30 | Anthropic Just Set a Trap for Claude | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 192 | 3,816 |
| 31 | Nanbeige4.3-3B vs MiniCPM5-15B-A2.5B: Why the Smaller Model Is Slower | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 222 | 4,964 |
| 32 | Do it All with Devin — Charlie Meyer & Giovanni D'Antonio, Cognition | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 142 | 4,972 |
| 33 | Our reaction to Fred Vasseur leaving Ferrari | podcast_episode | News | News | same | 142 | 3,697 |
| 34 | SaaS is officially dead...1 prompt to make your own app stack | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 147 | 3,668 |
| 35 | How a Tiny Chip Became America’s Biggest Weapon | podcast_episode | News | AI and Software / AI News & Launches | jev | 144 | 3,756 |
| 36 | Ranking EVERY 2027 F1 circuit with Carlos Sainz | podcast_episode | Lifestyle | Lifestyle | same | 227 | 4,600 |
| 37 | Gemini 4 Krypton Will Be HUGE! GPT-6.5 Astra LEAKED?! Claude Opus Next & DeepSeek V5! AI N | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 127 | 5,043 |
| 38 | OK Go DEBUNK | video | Visual Effects | Visual Effects | same | 154 | 5,019 |
| 39 | Fitbit for watch collectors ⌚ | video | Gadgets and Technology | Gadgets and Technology | same | 147 | 3,735 |
| 40 | Dawn of War 4 Guide: Adeptus Mechanicus - Beginner Build Order & Basics | video | Science Fiction and Fantasy | Tabletop RPG | jev | 179 | 3,691 |
| 41 | Fitbit Air after 120 days: Done with watches! | video | Gadgets and Technology | Gadgets and Technology | same | 146 | 3,738 |
| 42 | Someone Built Claude Code, but for Hacking | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 157 | 3,697 |
| 43 | Answer the Call - Talking About PVP on Nyx 1 \| Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 166 | 2,927 |
| 44 | Nobody Knew Anthropic Was This Far Ahead | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 140 | 3,722 |
| 45 | Agentic Code Review with Omnigent — Elise Gonzales & Bradford Chang, Databricks | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 136 | 3,753 |
| 46 | How FAST Can You Go Until You DIE? | video | Lifestyle | Visual Effects | jev | 358 | 3,539 |
| 47 | You Can't Vibe Code Your Business Rules Into Lean | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 108 | 3,790 |
| 48 | Costco Knows Something I Don't | video | Gadgets and Technology | Gadgets and Technology | same | 156 | 3,743 |
| 49 | People Aren't Buying Luxury Watches, Here's Why | video | Lifestyle | Lifestyle | same | 149 | 4,997 |
| 50 | 15 Mind Blowing Ways to Use Claude in 2027 | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 273 | 2,353 |
| 51 | Insane GitHub Repos You Need To Use Right Now | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 136 | 2,507 |
| 52 | Anthropic: "Your CLAUDE.md Is Making Claude Worse" | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 174 | 2,456 |
| 53 | Keep the Harness, Own Your Inference — Francisco Javier Arceo, Baseten | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 146 | 3,044 |
| 54 | HARU-122B - Same Voice AI, 30x Bigger Brain | video | AI and Software / Voice AI | AI and Software / Voice AI | same | 171 | 5,051 |
| 55 | 2026 Was the Year of … | podcast_episode | News | News | same | 138 | 3,724 |
| 56 | Google Just Solved the Biggest Problem With AI Images | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 154 | 5,057 |
| 57 | GPT-6.3 Astra vs Claude Fable 5.2: We Finally Have a New KING? (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 153 | 5,088 |
| 58 | GPT 6.3 Astra, HappyWan, Nano Banana 3, Vidu S3, ACE Music: AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 207 | 5,106 |
| 59 | AI Just Turned Learning Into a Video Game | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 136 | 5,175 |
| 60 | Every Type of Jacket Explained | video | Lifestyle | Lifestyle | same | 148 | 5,180 |
| 61 | Our Most Worn Watches of the Year for 2026 (Over 40 Creators Featured) | video | Lifestyle | Lifestyle | same | 133 | 5,200 |
| 62 | I Abruptly Stopped Drinking Caffeine And This Happened | video | Lifestyle | Lifestyle | same | 135 | 5,204 |
| 63 | What It Takes to Run a Company on Agent Swarms — Karan Vaidya, Composio | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 350 | 4,996 |
| 64 | I’ve Seen the Future and the Future is GOOD | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 138 | 5,193 |
| 65 | VFX Artists React to Bad & Great CGi 254 ft. Kane Parsons | video | Visual Effects | Visual Effects | same | 166 | 5,138 |
| 66 | 100x Engineer: The Claude Code Skill That Sounds Too Good to Be True | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 125 | 5,188 |
| 67 | 5 Controversial Things That Have Made My Life Better | video | Lifestyle | Lifestyle | same | 171 | 5,136 |
| 68 | Earning Autonomy: From Missions to Workstreams — Luke Alvoeiro, Factory | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 126 | 5,178 |
| 69 | Squadron 42 Skipped The Game Awards \| It Probably Shouldn't Have | video | Science Fiction and Fantasy | News | candidate | 148 | 5,160 |
| 70 | Don't fly a Reclaimer solo until you watch this! Star Citizen | video | Science Fiction and Fantasy | Tabletop RPG | jev | 145 | 5,155 |
| 71 | Horu - This Space Empire Game Could Change Everything! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 131 | 5,168 |
| 72 | Sarah Huckabee Sanders Says MAGA Isn’t Dead | podcast_episode | News | News | same | 381 | 4,945 |
| 73 | Touring the Smart Homes of my Enemies + BIG NEWS | video | Gadgets and Technology | Gadgets and Technology | same | 184 | 2,488 |
| 74 | Why Random Numbers In Code Are Impossible | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 189 | 2,463 |
| 75 | Submit to Verification. | video | News | News | same | 128 | 2,534 |
| 76 | Nvidia's Driver Is Open Source Now (Sort Of) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 147 | 3,269 |
| 77 | I Tested GPT-6.3 Astra. What You Need to Know. | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 220 | 3,768 |
| 78 | 433 - Decagone (Preview) | podcast_episode | Tabletop RPG | Tabletop RPG | same | 137 | 4,150 |
| 79 | I tested Google's Gemini AI glasses. It got weird | video | Gadgets and Technology | Gadgets and Technology | same | 141 | 5,177 |
| 80 | I Went Viral for Driving Coast-to-Coast. This Is the Real Story Since | video | Lifestyle | Lifestyle | same | 167 | 5,158 |
| 81 | Star Citizen...A Game For 30+ Year Olds | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 132 | 5,206 |
| 82 | Elite Dangerous Is 12 Years Old and REFUSES to Die | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 154 | 5,180 |
| 83 | Introducing Point to Point \| Rivian | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 119 | 5,216 |
| 84 | OpenAI Is So Back | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 154 | 5,178 |
| 85 | GPT-6.3 Astra is on ANOTHER LEVEL! OpenAI's Best AI Model! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 159 | 5,155 |
| 86 | Forget AGI. You're Surrounded by Low-Hanging Fruit — Lucas Meijer | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 336 | 4,969 |
| 87 | I Became a Gunner for an Ace Pilot in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 196 | 3,789 |
| 88 | wtf is Unhobbling & why your agent harness is holding Claude back | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | 137 | 3,856 |
| 89 | Midjourney V9 Stuns, Nano Banana 3 & a FREE AI Video Fix! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 148 | 3,852 |
| 90 | The company that guards your secrets just lost its own... | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 163 | 4,437 |
| 91 | I Found the Cheapest RAM (It's a scam) | video | Gadgets and Technology | Gadgets and Technology | same | 159 | 5,172 |
| 92 | 3 Brand New Claude Features - Explore, Profiles, and Apps | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 186 | 3,841 |
| 93 | O Block, 5 Years Later | video | News | News | same | 107 | 3,901 |
| 94 | PromQL in Elasticsearch: Vector matching, label_replace, and 9 more functions | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 165 | 3,816 |
| 95 | Andor is the Star Wars campaign I’ve always wanted | video | Tabletop RPG | Tabletop RPG | same | 162 | 4,616 |
| 96 | Harvest now, decrypt never: Post-quantum TLS is on by default in Elasticsearch | article | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 265 | 5,044 |
| 97 | Is Motorola ACTUALLY Back? | video | Gadgets and Technology | Gadgets and Technology | same | 176 | 5,152 |
| 98 | This Tiny Line of Code Crashes Computers in Seconds | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 426 | 4,917 |
| 99 | Emberverse and the Pre-Technological Mind | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 159 | 5,170 |
| 100 | Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 161 | 5,152 |
| 101 | Laravel did what? | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 186 | 5,129 |
| 102 | The Chips at the Center of Everything | podcast_episode | News | Gadgets and Technology | jev | 162 | 5,161 |
| 103 | The Supreme Court Weighs In on Third-Country Deportations | podcast_episode | News | News | same | 168 | 5,145 |
| 104 | Claude Model 7 + Anthropic RSI, GPT-6.3 Astra TODAY! & Superintelligence by 2028! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 153 | 5,192 |
| 105 | Orca Bots: Always-On AI Bots on Your Own Machine | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 182 | 5,183 |
| 106 | Skaldova Season 2 - Ep. 9: The Night That Won't End | podcast_episode | Tabletop RPG | Tabletop RPG | same | 190 | 3,818 |
| 107 | Master 97% of Claude Duet in Under 23 Minutes | video | AI and Software / Automation & No-Code AI | AI and Software / Agents & Harness Engineering | jev | 347 | 3,647 |
| 108 | New FREE local "Nanobanana" is here. 4K + precise editing | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 153 | 3,826 |
| 109 | Nano Banana 3 Is Here, And It's a Beast! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 139 | 3,861 |
| 110 | What Your AI Doesn't Know: The Latest Trends in Agent Searches — Jeffrey Pinner, Exa | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 190 | 3,444 |
| 111 | This profession reveals a lot about the state of the galaxy... | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 165 | 3,819 |
| 112 | Watergate: The Most Unnecessary Break-in in Political History | video | History | History | same | 130 | 3,847 |
| 113 | Anthropic Engineer Just Released A New Way Of Using Claude Code | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 174 | 3,792 |
| 114 | My New TV is a SCAM | video | Gadgets and Technology | Gadgets and Technology | same | 153 | 3,830 |
| 115 | ComfyUI Load Image Explained: Mask Editor, Masks and Load Images from Folder | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 128 | 4,762 |
| 116 | Every Proof That Kills Encryption, Ranked | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 155 | 5,188 |
| 117 | How to Make AI Video Look Like a Real Movie (HappyWan Breakdown) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 149 | 5,198 |
| 118 | One ES\|QL command, zero reindexing: Vector search on data Elasticsearch never embedded | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 141 | 5,097 |
| 119 | Your Boss Wants An AI Swarm Because Anthropic Used 16 Agents To Build A Compiler. Now What | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 132 | 5,092 |
| 120 | Building a Safe Software Factory — Andrew Finch, Sonar | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 308 | 4,903 |
| 121 | From Schumer to A.O.C.: The Democrats’ Generational Shift | podcast_episode | News | News | same | 250 | 4,954 |
| 122 | GPT-6.3 Astra TODAY!?, Gemini 4 Gallium, DeepSeek V5 Incoming, & Claude Sonnet 5.6! AI NEW | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 159 | 5,136 |
| 123 | NASAs Insane Rules for Code That Can't Crash | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 142 | 5,157 |
| 124 | Reacting to our 2026 F1 Championship table predictions | podcast_episode | Lifestyle | News | candidate | 206 | 5,122 |
| 125 | Delete Your Prompts | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 170 | 5,175 |
| 126 | Nice One, Microsoft | video | News | AI and Software / AI News & Launches | candidate | 149 | 5,248 |
| 127 | Why Every Influencer Is Suddenly Going Broke At The Same Time | video | News | News | same | 187 | 5,175 |
| 128 | Members Only Videos are a HUGE Problem on YouTube | video | Film and Video | AI and Software / AI News & Launches | jev | 158 | 3,836 |
| 129 | The 10 Most Embarrassing Open Issues on GitHub | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 180 | 2,476 |
| 130 | Claude just claimed 8 more unsolved Math problems... | video | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | jev | 160 | 1,343 |
| 131 | 🚨🚨 Building A Game That Is Out Of This World 🚨🚨 #ad | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 166 | 1,385 |
| 132 | I Tested Rivian’s New Self-Driving...Did They Finally Do It? | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 204 | 2,144 |
| 133 | Stop Rambling: The 3-2-1 Speaking Trick That Makes You Sound Like A CEO | video | Lifestyle | Lifestyle | same | 142 | 2,544 |
| 134 | I Tried Rivian's Point to Point Autonomy: Here's What Happened | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 157 | 2,227 |
| 135 | Rivian Gave me Access to Their Self Driving - It’s Impressive | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 139 | 2,552 |
| 136 | My First Rivian Point To Point Ride! Incredible Progress Shown On The Hardest Route I Coul | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 156 | 1,397 |
| 137 | all "Political Debate" content is just this... | video | Humor | Humor | same | 191 | 2,054 |
| 138 | AFK Engineering (Part 3): Gemini Audio & Live API — Thor Schaeff, Google DeepMind | video | AI and Software / Voice AI | AI and Software / Voice AI | same | 134 | 1,463 |
| 139 | Vietnam: How Nixon’s Dirty Tricks Sabotaged Peace in 1968 | video | History | History | same | 144 | 2,084 |
| 140 | AFK Engineering (Part 2): Gemini Managed Agents — Philipp Schmid, Google DeepMind | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 327 | 2,340 |
| 141 | Claude Just Released the New Rules of How to Prompt it | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 164 | 2,484 |
| 142 | AI ruined google docs. I removed it. | video | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | 145 | 2,585 |
| 143 | Claude Fable 5.2 Changed Motion Graphics Forever | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 150 | 2,531 |
| 144 | Elasticsearch ES\|QL HIGHLIGHT: One query to mark them all | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 218 | 3,501 |
| 145 | AI Motion Graphics Showdown: Claude vs Gemini vs ChatGPT | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 144 | 2,527 |
| 146 | Fall of Atlantis - RPG Review | video | Tabletop RPG | Tabletop RPG | same | 180 | 2,497 |
| 147 | Google Just Turned Human Cells Into Tokens (CellGemma) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 116 | 3,447 |
| 148 | AFK Engineering (Part 1): From Terminal to Remote Agents — Ivan Leo, Google DeepMind | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 163 | 3,780 |
| 149 | Jess Lanzillo on D&D and White Wolf! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 347 | 3,611 |
| 150 | #271. Critical Role LIVE ACTION Movie! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 142 | 4,889 |
| 151 | Inside the Freakout Over Encryption | podcast_episode | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 134 | 5,251 |
| 152 | Claude Opera 5.6 LEAK? GPT-6.3 Astra Incoming, Nano Banana 3 & Gemini 4 Krypton! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 166 | 5,243 |
| 153 | AI Is Already Editing YouTube Videos | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 155 | 5,247 |
| 154 | Nano Banana 3 + Claude PRINTS the Most Beautiful Web Designs | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 140 | 5,257 |
| 155 | Music Assistant is WAY More Powerful Than I Thought! | video | AI and Software / Automation & No-Code AI | Gadgets and Technology | jev | 154 | 5,287 |
| 156 | I tested EVERY single IP KVM | video | Gadgets and Technology | Gadgets and Technology | same | 178 | 5,266 |
| 157 | One Switch To Rule Them All? TESmart 8K KVM Review (Long Term Test Review) | video | Gadgets and Technology | Gadgets and Technology | same | 149 | 5,308 |
| 158 | The Real Reason RAM Is So Expensive Right Now | video | Gadgets and Technology | Gadgets and Technology | same | 148 | 5,312 |
| 159 | Build Your Own Agent Harness with eve and Vercel — Owen Kephart, Vercel | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 152 | 3,937 |
| 160 | Giving My Kids the ONLY Affordable PC Upgrade | video | Gadgets and Technology | Gadgets and Technology | same | 260 | 3,814 |
| 161 | Here's why the OSR is unstoppable | video | Tabletop RPG | Tabletop RPG | same | 148 | 3,938 |
| 162 | Can you light a fire with moonlight? | video | Humor | Humor | same | 164 | 3,947 |
| 163 | The Mark of Caine | video | Film and Video | Film and Video | same | 140 | 4,272 |
| 164 | Is Your Fleet Ready for Ground Vehicle Play in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 142 | 5,336 |
| 165 | 2026 was freakin nuts for D&D | video | Tabletop RPG | Tabletop RPG | same | 179 | 5,297 |
| 166 | Bringing Nano Banana 3 to Google Flow | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 183 | 5,264 |
| 167 | Abu Dhabi GP Driver Ratings | podcast_episode | Lifestyle | News | candidate | 283 | 5,167 |
| 168 | This RPG Makes D&D's Magic Look Like Childs Play | video | Tabletop RPG | Tabletop RPG | same | 172 | 5,259 |
| 169 | 900 Free 3D Models in ComfyUI \| Turn Clay into Realistic Images (Ep46) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 240 | 5,162 |
| 170 | The 10 AI Skills That Will Create Millionaires in 2027 | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 190 | 5,232 |
| 171 | Teaching an agent to dream: The four memory APIs in Elastic Context Engine | article | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 162 | 3,918 |
| 172 | Elastic nightshift AI SRE: from alert to root cause and fix | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 136 | 3,939 |
| 173 | Who Survived the Great Dying – and Why | video | History | History | same | 194 | 3,869 |
| 174 | 7 AI Predictions For 2027 (And Why You Can Stop Chasing Every Release) | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 181 | 4,630 |
| 175 | Google's New Way Of Designing With AI Is Actually Insane | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 146 | 5,258 |
| 176 | Welcome to Age of Dragons! | video | Tabletop RPG | Tabletop RPG | same | 200 | 5,215 |
| 177 | I Tested IBM’s Free Docling V2 Models on 110 Pages | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 144 | 5,283 |
| 178 | The Rise of the Agent Workforce: Rethinking Agent Infrastructure — Ankit Mathur, Databrick | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 170 | 5,072 |
| 179 | A Rare Microsoft Win | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 150 | 5,293 |
| 180 | The Gen Z Car Hack: Buy in Texas, Pay $800 to Ship It, and Skip the Dealer Markup \| Networ | video | Lifestyle | Lifestyle | same | 139 | 5,298 |
| 181 | 10 Fitbit Air Features You NEED To Know! | video | Gadgets and Technology | Gadgets and Technology | same | 154 | 5,258 |
| 182 | iPhone Duo: After the Hype, Is It STILL Worth It? | video | Gadgets and Technology | Gadgets and Technology | same | 169 | 5,250 |
| 183 | Sold My 2022 Rivian R1T Quad to Carvana!! Best Truck Ever @Rivian #rivian #r1t | video | Gadgets and Technology | Gadgets and Technology | same | 126 | 5,299 |
| 184 | Divinity Is Trying To Top Baldurs Gate 3 - Luke Reacts | video | Tabletop RPG | Tabletop RPG | same | 164 | 5,297 |
| 185 | I Stopped Wearing The Apple Watch (Here's What Happened) | video | Gadgets and Technology | Gadgets and Technology | same | 150 | 5,330 |
| 186 | The Secret Money Behind Trump’s D.C. Makeover | podcast_episode | News | News | same | 144 | 5,329 |
| 187 | HappyWan: The Best AI Video Model Yet? 45 Seconds, Sound & Dialogue in ONE Generation! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 156 | 5,292 |
| 188 | Episode 46 \| Jenny White \| Strategic Account Director at Televerde | podcast_episode | Lifestyle | AI and Software / AI Strategy & Forward-Deployed | jev | 396 | 5,023 |
| 189 | Photo to Searchable Text in One Request: jina-ocr-v1 on Elastic | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 291 | 5,129 |
| 190 | They’re finally doing it | video | News | News | same | 127 | 5,305 |
| 191 | Blackwatch Command - Total War Meets Stellaris in Space! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 158 | 5,279 |
| 192 | I Asked Reddit What They Wanted to Know About Car Dealers | video | Lifestyle | Lifestyle | same | 214 | 3,860 |
| 193 | One Planet Cost Me 12 Ships \| Total War in Space Meets Empire at War \| Blackwatch Command  | video | Science Fiction and Fantasy | Tabletop RPG | jev | 158 | 3,894 |
| 194 | Why Battle For Middle Earth Is Better Than Ever In 2026 (Lord of the Rings RTS) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 158 | 3,908 |
| 195 | Doug DeMuro Thinks The Rivian R2 is the Best EV Ever? | video | Gadgets and Technology | News | jev | 136 | 3,938 |
| 196 | 10 Incredible New RTS Mods You Need to Try! | video | Lifestyle | Film and Video | jev | 163 | 3,874 |
| 197 | You're Not Behind: Why Everyone SEEMS To Have More Money Than You | video | Lifestyle | Lifestyle | same | 143 | 3,942 |
| 198 | Seth Green explains the hilarious "Mara Jade" George Lucas freak-out video! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 158 | 1,350 |
| 199 | PHP's biggest defender just rebuilt his life's work in Rust... | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 182 | 1,361 |
| 200 | I deleted 90% of my harness (And It Got Better) — Philipp Schmid, Google DeepMind | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 142 | 1,575 |
| 201 | HappyWan is 2.5x Cheaper Then Seedance 2.5 - Is It Better? | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 127 | 2,596 |
| 202 | Your Friend’s Parents Are Paying For Their Stuff | video | Lifestyle | Lifestyle | same | 120 | 3,325 |
| 203 | Car Dealerships Are Finally Facing the Consequences | video | News | News | same | 194 | 5,284 |
| 204 | How Elasticsearch ES\|QL queries files on S3 without indexing | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 131 | 3,946 |
| 205 | Pomelli can now turn your photos and video clips into short promo videos. | article | AI and Software / Generative Media | AI and Software / AI News & Launches | jev | 237 | 5,121 |
| 206 | The World's First 4K Monitor Was INSANE | video | Gadgets and Technology | Gadgets and Technology | same | 212 | 5,164 |
| 207 | The Darién Gap: The Deadliest Jungle On Earth | video | News | History | jev | 150 | 3,865 |
| 208 | The Wildest AI Film Trailer You'll See Today: Terminator Dragon (HappyWan) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 198 | 2,536 |
| 209 | A Comprehensive Guide to the Tudor Black Bay In Switzerland - Over 20 Watches Discussed | video | Gadgets and Technology | Lifestyle | jev | 116 | 1,366 |
| 210 | Define Kibana data views and Discover sessions as code, and ship them through CI/CD | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 343 | 2,734 |
| 211 | AI Filmmaker Explains: AI Video Is the Biggest Opportunity of 2027 | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 293 | 1,388 |
| 212 | One Rule, One Throwaway Skill: Agent Migrations with ast-grep — Justin Poehnelt, Helen’s F | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 144 | 2,555 |
| 213 | Star Citizen Still Sabotages Its Own Most Amazing Moments (Ft. For Science) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 147 | 2,582 |
| 214 | El Niño Is Here, and It’s Brutal | podcast_episode | News | News | same | 165 | 3,050 |
| 215 | GPT-6.3 Astra HUGE Leak, DeepSeek V5 Incoming, Gemini 4 Max & NEW Gemini Pixelbots! AI NEW | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 149 | 3,859 |
| 216 | Claude Code Can Now "Watch" Videos... But There's a Catch | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 222 | 5,178 |
| 217 | Is Motorola... Back? | video | Gadgets and Technology | Gadgets and Technology | same | 173 | 3,836 |
| 218 | Machine Trust — CJ Avilla, Anthropic | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 194 | 5,185 |
| 219 | Abu Dhabi GP Race Review | podcast_episode | News | News | same | 134 | 5,296 |
| 220 | Answer the Call - Talking Ground Vehicles in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 174 | 5,232 |
| 221 | How Nixon’s Paranoia Paved the Road to Watergate | video | History | History | same | 186 | 5,219 |
| 222 | I Invented an Instrument That PLAYS the WIND! | video | Science Fiction and Fantasy | Gadgets and Technology | candidate | 144 | 5,270 |
| 223 | What really happens in a projector factory… | video | Gadgets and Technology | Gadgets and Technology | same | 125 | 5,310 |
| 224 | Leopold Aschenbrenner's 2027 Predictions Miss How Companies Actually Change. | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 170 | 5,254 |
| 225 | Tesla Owner Drives the 2027 BMW X5 - This Ruined Me | video | Lifestyle | Gadgets and Technology | candidate | 175 | 5,259 |
| 226 | Once in a Lifetime // Talking Heads // POMPLAMOOSE | video | Film and Video | Lifestyle | candidate | 225 | 3,848 |
| 227 | How NPCs see players doing speedruns: | video | Humor | Humor | same | 110 | 3,964 |
| 228 | The Sunday Drive Ep. 1 - Rivian Autonomy and AI Day | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 205 | 1,377 |
| 229 | I Investigated The Weight Loss Drug Epidemic | video | Lifestyle | Lifestyle | same | 356 | 1,391 |
| 230 | This 22 MB AI Can See Everything! (Mirage) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 253 | 3,068 |
| 231 | Cursor Engineer's Fastest Growing Repo Is The Best Claude Code System | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 145 | 1,873 |
| 232 | This "wizard" thinks he ISN’T getting the death penalty. | video | Humor | Humor | same | 302 | 3,704 |
| 233 | RJ Scaringe: Self-Driving Cars, Next 10 years Changes EVERYTHING, Robots, AI impacts Socie | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 145 | 4,745 |
| 234 | How This Movie Erased Rome for 36 Years | video | Film and Video | Film and Video | same | 131 | 5,218 |
| 235 | RivianOS 2 \| Rivian | video | AI and Software / AI News & Launches | Gadgets and Technology | jev | 171 | 5,254 |
| 236 | Atlas VTT \| Free, Open-Source Virtual Tabletop Inside Obsidian (Open Beta Trailer) | video | Tabletop RPG | Tabletop RPG | same | 191 | 5,233 |
| 237 | Scaling charging for R2 and beyond \| Rivian Adventure Network | video | Gadgets and Technology | Gadgets and Technology | same | 176 | 5,252 |
| 238 | The Silmarillion in 30(ish) Minutes | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 141 | 5,304 |
| 239 | The 100-Year Plan to Transform Scotland | video | News | News | same | 169 | 3,932 |
| 240 | What HIMYM Understands About Being Lonely That Nobody Else Does | video | Film and Video | Film and Video | same | 166 | 3,944 |
| 241 | Could a Victorian Child Survive Taco Bell? | video | Humor | Humor | same | 203 | 3,876 |
| 242 | The Problem with the Naboo Starfighter in the Phantom Menace | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 156 | 3,917 |
| 243 | This is the actual SIZE of the BUILDING from FICTION! 😱🤯(3D Comparison) | video | Science Fiction and Fantasy | Visual Effects | jev | 200 | 5,096 |
| 244 | Everything We Knew About T. Rex Is Wrong | video | History | History | same | 144 | 5,268 |
| 245 | Inference Engineering for Coding Agents — Philip Kiely, Baseten | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Coding Agents & Software Factories | jev | 126 | 5,300 |
| 246 | Unlimited SVG - OCR Learns to Draw | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 186 | 5,244 |
| 247 | Scalpers Are Finally Losing Everything | video | News | News | same | 158 | 3,916 |
| 248 | The End of the Cybertruck, a Culture War on Wheels | podcast_episode | News | Gadgets and Technology | candidate | 151 | 2,561 |
| 249 | Gemini 4 Cobalt & Gluon, Claude Sonnet 5.6 Next Week, Anthropic Model 5 & Grok 4.8! AI NEW | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 152 | 2,570 |
| 250 | Dario is at it again... | video | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | candidate | 143 | 2,668 |
| 251 | Cryptography crisis, exotic spheres, Minimax M4, Qwen4 35B, Gemini 4 Live: AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 119 | 2,865 |
| 252 | Docker made a VM?? (Docker Sandboxes) | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 129 | 3,970 |
| 253 | The Empire Strikes Back Is NOT the Movie You Remember | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 162 | 2,539 |
| 254 | Things I Didn't Know About Money Until I Married a CFP | video | Lifestyle | Lifestyle | same | 156 | 2,545 |
| 255 | 61 Simple Things Everyone Should Have in Their Home | video | Lifestyle | Lifestyle | same | 147 | 2,778 |
| 256 | A Field Guide to Agent Shapes: From Long-Horizon to Open-Ended — Yacine Mahdid, Datadom | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 178 | 3,916 |
| 257 | This AI Operating System Is Smaller Than This Thumbnail (llm.asm) | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 225 | 3,881 |
| 258 | AI News: One of the Wildest Weeks of the Year | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 167 | 4,698 |
| 259 | Reaction to Abu Dhabi GP qualifying | podcast_episode | News | Film and Video | jev | 286 | 5,214 |
| 260 | VFX Artists React to Bad & Great CGi 253 ft. Lorne Peterson | video | Visual Effects | Visual Effects | same | 172 | 5,322 |
| 261 | Your CPU has a COOLER BUILT IN | video | Gadgets and Technology | Gadgets and Technology | same | 135 | 5,354 |
| 262 | We Tested the 115" TV Built for Millionaires | video | Gadgets and Technology | Gadgets and Technology | same | 167 | 5,292 |
| 263 | Why the Palm Springs Housing Market Crashed | video | Lifestyle | Lifestyle | same | 144 | 3,947 |
| 264 | Under 40 Hours! Porsche Taycan Cannonball Run - Pushing For The NY To LA Electric Record | video | Lifestyle | Lifestyle | same | 164 | 3,916 |
| 265 | "Broke From Gooning!" Caleb Hammer Exposes The Purchases Destroying This Generation│Jack N | video | Lifestyle | Lifestyle | same | 190 | 3,887 |
| 266 | No Wonder He Played Villains So Well... | video | Film and Video | Film and Video | same | 148 | 4,362 |
| 267 | Jack Black Explains Why He Stormed Off The Set Of “Tropic Thunder” \| Conan O'Brien Needs A | video | Humor | Humor | same | 249 | 5,190 |
| 268 | SpaceX Engineer Explains: The New Rules of Building With AI | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 178 | 5,264 |
| 269 | The Rivian R2 After 5000 Miles - A Frustratingly Good Car | video | Gadgets and Technology | Gadgets and Technology | same | 161 | 5,278 |
| 270 | MKBHD Reviews My Cars \| Garage Reveal | video | Lifestyle | Lifestyle | same | 154 | 5,286 |
| 271 | Why Ramsey Would NEVER Hire Caleb Hammer \| George Kamel | video | Lifestyle | Lifestyle | same | 153 | 5,276 |
| 272 | Judgement Is the Last Job — Ishaan Dey, Google DeepMind | video | AI and Software / Agents & Harness Engineering | AI and Software / AI Strategy & Forward-Deployed | candidate | 152 | 5,264 |
| 273 | Star Citizen is Finally Introducing a "Long Lost" Feature From 8 Years Ago | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 154 | 5,268 |
| 274 | I Just Bought 10,000 Shares of Rivian. Here’s Why I’m Not THAT Crazy | video | Lifestyle | Lifestyle | same | 174 | 5,261 |
| 275 | Ladybird Is Here... And It's Not Another Chrome Clone | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 177 | 5,249 |
| 276 | The 2 GREATEST D&D Adventures From EVERY Edition! | video | Tabletop RPG | Tabletop RPG | same | 146 | 3,919 |
| 277 | Overloaded by Slop \|\| CheckPoint 656 | video | News | News | same | 393 | 3,673 |
| 278 | Plug-in Solar Is Insane. | video | Gadgets and Technology | Gadgets and Technology | same | 228 | 3,874 |
| 279 | Anvil Liberator Review \| Star Citizen 4.10 4K Gameplay | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 147 | 3,946 |
| 280 | I Rewatched Disney’s Star Wars It’s Worse Than You Remember | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 136 | 4,469 |
| 281 | I hacked Alexa!!! NO MORE ADs | video | AI and Software / Automation & No-Code AI | Gadgets and Technology | candidate | 169 | 5,258 |
| 282 | Jesse Eisenberg Is Trying to Be Good, but Fame Keeps Getting in the Way | podcast_episode | Lifestyle | Film and Video | candidate | 146 | 5,250 |
| 283 | MiniMax M4 is INSANE! Powerful, Fast & Cheap! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 181 | 5,207 |
| 284 | VFX Artists React to Bad & Great CGi 253 ft. Lorne Peterson [EXTENDED] | video | Visual Effects | Visual Effects | same | 131 | 5,231 |
| 285 | Uh... Is Encryption Broken Now? | video | News | AI and Software / Security & AI Safety | candidate | 164 | 2,510 |
| 286 | UPDATED: The New Job of the Data Team Is Providing Context to AI — George Fraser, Fivetran | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 139 | 2,546 |
| 287 | AI Agents Are Reverse-Engineering Apps. This Tool Fights Back (BLA) | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 120 | 1,370 |
| 288 | 432 - World of Warcraft Gameplay Expansion | podcast_episode | Tabletop RPG | Tabletop RPG | same | 148 | 2,562 |
| 289 | The Future of Bounty Hunting in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 134 | 2,566 |
| 290 | Stop Prompting, Start Delegating — Ross Cefalu & Dex Horthy, Factory | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 139 | 3,438 |
| 291 | SaltEMike Reacts to Star Citizen \| Behind the Ships: Ground Vehicles in Alpha 5.0 | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 266 | 3,783 |
| 292 | Purging The Witch Wood of Godless Horrors \| BODYCAM | video | Science Fiction and Fantasy | Film and Video | jev | 159 | 4,649 |
| 293 | This Is The Only Claude Code Tutorial You Ever Need | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 148 | 5,262 |
| 294 | Reaction to Abu Dhabi GP practice | podcast_episode | News | News | same | 264 | 5,143 |
| 295 | I tried Amazon's new open-weight model... can it beat China? | video | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | 187 | 5,224 |
| 296 | Claude + Blender Got Even Better for Making AI Videos (NEW Method) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 196 | 3,863 |
| 297 | Portal 2's Source Code Leaked (and it's hilarious) | video | Humor | AI and Software / Software Engineering & DevOps | jev | 183 | 3,888 |
| 298 | The Star Wars RPG That Helped Build the Galaxy Is Back — for Free | video | Tabletop RPG | Tabletop RPG | same | 327 | 2,408 |
| 299 | These FREE AI Tools are INSANE \| FREE & LOCAL #1 | video | AI and Software / Generative Media | AI and Software / AI News & Launches | jev | 203 | 1,510 |
| 300 | Enhance in Kibana: Review and restyle an existing dashboard with one click | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 161 | 2,549 |
| 301 | Musings about the Muse Charm | video | Gadgets and Technology | Gadgets and Technology | same | 219 | 3,547 |
| 302 | Could AI Actually Wipe Out Humanity? Here's Why I Don't Think So. | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 129 | 2,578 |
| 303 | Fighting Slop — Ankit Jain, Aviator | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 206 | 2,494 |
| 304 | A Look Back on The Force Awakens | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 146 | 2,559 |
| 305 | Google stop banning People | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 157 | 3,194 |
| 306 | SambaNova - Optimizing Your Latency Budget | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 141 | 3,923 |
| 307 | 39 Essential Claude Code Tricks in Just 17 Minutes | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 186 | 4,514 |
| 308 | Can A.I. Help You Get a Second Date? | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 140 | 5,211 |
| 309 | The Public Interrogation of Jensen Huang | podcast_episode | News | News | same | 176 | 5,152 |
| 310 | Qwen 4 35B IS THE BEST Local AI Model Yet! Basically Opus Locally! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 196 | 5,156 |
| 311 | What the Hell Is Going On With Tech? | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 238 | 5,194 |
| 312 | Skaldova Season 2 - Ep. 8: The Neverending Fey Yonder | podcast_episode | Tabletop RPG | Tabletop RPG | same | 252 | 5,169 |
| 313 | Everything You Need to Know About the “Emergency” AI Situation | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 138 | 5,307 |
| 314 | Should This Merge? — Itamar Friedman, Qodo | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 157 | 5,263 |
| 315 | Writing Just One Function In Rust (Huge Performance Gains) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 140 | 5,260 |
| 316 | The latest AI news we announced in November 2026 | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 158 | 5,246 |
| 317 | The Strange History of the Dodo | video | History | History | same | 238 | 5,135 |
| 318 | Try Pillowfort, an experimental game creation tool built with game creators | article | AI and Software / Software Engineering & DevOps | AI and Software / AI News & Launches | candidate | 213 | 5,167 |
| 319 | Who Tries to SKIP a Free $5000 Upgrade?? - AMD $5000 Ultimate Tech Upgrade | video | Gadgets and Technology | Gadgets and Technology | same | 164 | 5,346 |
| 320 | Gods Don't Give Gifts - Official Trailer 2 (2026) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 151 | 5,272 |
| 321 | ComfyUI Save Image Explained: Preview Image, Output Folder and Metadata | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 133 | 5,310 |
| 322 | Ctrl + Z comes to Kibana dashboards: 100 steps of undo, plus multilayer ES\|QL charts | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 176 | 3,792 |
| 323 | I Built a Fully Local JARVIS That Runs My Software Factory (Here's How) | video | AI and Software / Voice AI | AI and Software / Coding Agents & Software Factories | jev | 418 | 3,634 |
| 324 | 8 Tech Giants Say Change Encryption ASAP | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 144 | 3,901 |
| 325 | AI Just Changed the Rules of the Internet. | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 140 | 3,927 |
| 326 | What Will You Build When AI Is 10x Faster? — Natalie Serrino, Gimlet Labs | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 155 | 2,581 |
| 327 | Build a Coding Agent Harness From an Empty Loop — Tejas Kumar, IBM | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | 173 | 2,547 |
| 328 | The Woman at the Center of the Nvidia Spy Saga | podcast_episode | News | News | same | 348 | 3,137 |
| 329 | NixOS 26.11 released | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 138 | 3,893 |
| 330 | Gemini 5 Preview HUGE Leak, MiniMax M4, NEW Claude Opus & Sonnet Next Checkpoint! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 198 | 2,876 |
| 331 | Quantum Safe Encryption Is Accidentally Breaking Government Censors | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 177 | 3,850 |
| 332 | Oh he admitted it | video | News | News | same | 144 | 3,906 |
| 333 | From Filesystems to Databases — Joe Zein, Soal Labs | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 294 | 3,770 |
| 334 | The App Era Is Ending. Even Salesforce Says You Might Never Need To Log In Again. | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 133 | 3,929 |
| 335 | ByteDance Drops Seedance VR & a Vision Pro Killer! | video | Gadgets and Technology | Gadgets and Technology | same | 146 | 4,339 |
| 336 | Closing the Agentic Loop — Kent C. Dodds | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 191 | 5,253 |
| 337 | Did AI just crack the 49 year old math that secures the internet? | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 145 | 5,303 |
| 338 | M-M-Max Headroom Showed Us The Future | podcast_episode | Science Fiction and Fantasy | Film and Video | jev | 148 | 5,310 |
| 339 | Can an 0.08$/sec AI Video Generator Beat Seedance 2.5? | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 142 | 5,317 |
| 340 | Encore Episode: What Warren Buffett Understood About Capitalism | podcast_episode | News | News | same | 149 | 5,303 |
| 341 | Why NO ONE Will Sell You the Best Thermal Paste | video | Gadgets and Technology | Gadgets and Technology | same | 171 | 5,262 |
| 342 | Secretly Filming U.S. Marine War Crimes | video | Film and Video | Film and Video | same | 173 | 3,881 |
| 343 | Star Wars: Starfighter \| Another Symptom of Disney's Bigger Problem | video | Film and Video | Film and Video | same | 146 | 3,921 |
| 344 | From 52k to 112k log lines/s: 3 settings and logsdb_columnar in Elasticsearch | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 248 | 3,831 |
| 345 | Stripe’s Head Of Design Just Revealed A Fix To AI Design | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 196 | 3,884 |
| 346 | The Anthropic Situation | video | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | jev | 205 | 3,866 |
| 347 | Unfortunately, Never Hitting Your Claude Limit is Too Easy | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 125 | 4,420 |
| 348 | Your Automation Is Overthinking It — Chibi Vikram & Kevin Bernstein, UiPath | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 165 | 3,925 |
| 349 | Nemotron-Labs-Image-30B-A3B - Autoregressive Images | video | AI and Software / Models, Training & Research | AI and Software / Generative Media | jev | 144 | 2,586 |
| 350 | Forgotten Realms’ Guide to the Dalelands and Mythmakers! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 304 | 2,421 |
| 351 | #270. Get Your DM to Approve ANY D&D Class \| Eldritch Lorecast | podcast_episode | Tabletop RPG | Tabletop RPG | same | 150 | 1,911 |
| 352 | Life Inside Russia and Ukraine’s ‘Kill Zone’ | podcast_episode | News | News | same | 150 | 2,548 |
| 353 | 8 NEW Gemini Models Incoming, Amazon Ergo is INSANE, Claude Sonnet 5.6 & OpenAI in Trouble | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 156 | 2,478 |
| 354 | I didn't expect this from Amazon | video | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | 201 | 3,804 |
| 355 | Our 2026 Abu Dhabi GP predictions | podcast_episode | Lifestyle | Film and Video | jev | 169 | 2,444 |
| 356 | New AI breakthrough changes everything (Plato’s Key) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 151 | 3,921 |
| 357 | 431 - Hope Dies Last with Mike Underwood | podcast_episode | Tabletop RPG | Tabletop RPG | same | 191 | 3,663 |
| 358 | Laravel Rust Has Landed And It's Fast (Explained in 5 minutes) | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 140 | 2,571 |
| 359 | ByteDance Drops Seed Audio 1.5 & Seedance 3.0 Leaks Are Wild! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 171 | 2,557 |
| 360 | Anthropic just cracked Internet Encryption | video | AI and Software / Security & AI Safety | AI and Software / AI News & Launches | jev | 164 | 3,479 |
| 361 | Building World-Class GTM into an Agent — Mihail Eric, Monaco | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 155 | 2,562 |
| 362 | Squadron 42 Gameplay Follow-Up Q&A Session | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 147 | 2,270 |
| 363 | Hubworld: Aidalon is everything I wanted Netrunner to be | video | Tabletop RPG | Tabletop RPG | same | 153 | 2,567 |
| 364 | The Worst Launch I’ve Ever Seen - GoogleBook | video | Gadgets and Technology | Gadgets and Technology | same | 149 | 2,584 |
| 365 | 🚨🚨 ADVENT OF CODE 🚨🚨 | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 166 | 2,561 |
| 366 | Qatar GP Driver Ratings | podcast_episode | Lifestyle | Lifestyle | same | 238 | 3,722 |
| 367 | I’m Really Mad About Twilight Sword | video | Tabletop RPG | Tabletop RPG | same | 162 | 3,894 |
| 368 | How to Upscale AI Videos in ComfyUI \| RelayVSR 2x & 4x (Ep45) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 180 | 4,881 |
| 369 | Who's asking? Per-user Elasticsearch access for Amazon Bedrock AgentCore agents | article | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 153 | 5,224 |
| 370 | Someone Broke In Overnight. Let’s Find Out Who — DAY 1 TryHackMe 2026 | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 447 | 4,959 |
| 371 | That Time Almost Everything Died | video | History | History | same | 128 | 5,304 |
| 372 | I'm Seeing 10 Job Changes Inside Companies That Layoff Headlines Don't Show. | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 182 | 5,247 |
| 373 | The New Job of the Data Team Is Providing Context to AI — George Fraser, Fivetran | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 166 | 5,344 |
| 374 | Higgsfield Co-Founder: Anyone Can Make Money With AI Video | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 147 | 5,337 |
| 375 | Quinns Quest Reviews: Doomsong & Outcast Silver Raiders | video | Tabletop RPG | Tabletop RPG | same | 170 | 5,319 |
| 376 | Caveling-2-Mini: Half the Inkling Thinking, Twice as Fast | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 135 | 5,363 |
| 377 | Abdul El-Sayed on Shaking Up Washington, and His Own Party | podcast_episode | News | News | same | 200 | 5,318 |
| 378 | Better Stack launches Cloud | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 188 | 5,350 |
| 379 | Claude 6 DELAYED?! Qwen 4 35B, Grok 4.8 Preview, Google’s AI Takeover & Opus 5.6 Nerf! AI  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 230 | 5,282 |
| 380 | AI Didn't Break Encryption. Here's What It Did | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 178 | 5,333 |
| 381 | Is it finally over? | video | News | Gadgets and Technology | jev | 131 | 5,362 |
| 382 | Don't Buy a Skylight Calendar. Build This. | video | Gadgets and Technology | Gadgets and Technology | same | 178 | 5,298 |
| 383 | The “Little Weirdos” We Found In The Mariana Trench | video | News | News | same | 155 | 5,329 |
| 384 | The biggest launch in gaming history has one major flaw... | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 160 | 5,317 |
| 385 | Scaling Enterprise AI: Platform Challenges Beyond MCP — Utkarsh Shrivastava, Netflix | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 165 | 3,939 |
| 386 | 8 PC Upgrades That Are Still Cheap | video | Gadgets and Technology | Gadgets and Technology | same | 171 | 3,944 |
| 387 | The Most Winning Trees in the World | video | Lifestyle | Lifestyle | same | 219 | 2,521 |
| 388 | How Humans Caused the Mammoths to Go Extinct | video | History | History | same | 128 | 2,612 |
| 389 | 430 - Exploring the World of Warcraft (Preview) | podcast_episode | Science Fiction and Fantasy | Tabletop RPG | jev | 226 | 3,884 |
| 390 | This Browser Tab Is Running a Real Linux Kernel (unkernel) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 151 | 2,559 |
| 391 | These 8 New Features Completely Change How You Use Claude | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 201 | 3,813 |
| 392 | Anthropic Just Delayed the Next Claude | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 154 | 3,889 |
| 393 | Why your agent forgets: The 5 jobs a memory system has to do before it’s worth building on | article | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 269 | 2,491 |
| 394 | The Zen Master of Python | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 152 | 2,588 |
| 395 | What If You Cut A Deep Sea Internet Cable? | video | Gadgets and Technology | Gadgets and Technology | same | 131 | 2,607 |
| 396 | Proactive Agent Engineering — Sydney Runkle, LangChain | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 147 | 2,752 |
| 397 | Why A.I. Is Pitting Schools Against Google | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 158 | 3,949 |
| 398 | Google Just Fixed AI-Written Frontend Code (Modern Web Guidance) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 182 | 3,944 |
| 399 | Gemini 4 Helium, Google RSI CONFIRMED, Claude Opus & Haiku 5.6, Grok 5, Step 5! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 239 | 4,760 |
| 400 | Pilots Landing During LAX Earthquakes - 3D Replay in God's Eye View | video | News | News | same | 156 | 5,368 |
| 401 | The Claude sabotage drama is getting weird | video | AI and Software / Evals & Observability | AI and Software / Security & AI Safety | jev | 146 | 5,371 |
| 402 | Qatar GP Race Review | podcast_episode | News | News | same | 167 | 5,353 |
| 403 | The True Cost of AI Coding — Scott Tolinski, Syntax | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 180 | 5,342 |
| 404 | Answer the Call - Talking Professions in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 159 | 5,366 |
| 405 | The Nazis Thought They Were the Good Guys | video | History | History | same | 154 | 3,989 |
| 406 | I am One Failure Away From Data Loss | video | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | 119 | 4,030 |
| 407 | Stop Hitting Try Again on Weird AI Answers (Do This Instead) | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 299 | 3,830 |
| 408 | How I Use Seedance 2.5 & Claude Fable 5.2 For AI Filmmaking | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 133 | 4,015 |
| 409 | I Gave Claude 100 Real Freelance Jobs (It Hit a Wall) | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 158 | 4,817 |
| 410 | Anthropic Just Revealed Your Biggest Claude Code Workflow Mistake | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 199 | 3,966 |
| 411 | Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 130 | 4,013 |
| 412 | SenseNova Loop-9B: The In-Between Looped Model | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 142 | 4,000 |
| 413 | ‘Modern Love’: Isabel Allende and Her Mother Told Each Other (Almost) Everything | podcast_episode | Lifestyle | Lifestyle | same | 308 | 3,825 |
| 414 | Bonsai 2.5 27B IS INSANE! Opus Level BUT ONLY 6GB & That Runs on ONE GPU! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 139 | 4,023 |
| 415 | Quantum gravity, GTA 6 cracked, VP vs VNP, Claude gets dumb, GLM 5.4: AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 158 | 3,991 |
| 416 | Your Local AI Gets Smarter While It Dreams (Using songe) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 150 | 1,394 |
| 417 | Reaction to Qatar GP qualifying | podcast_episode | News | News | same | 183 | 3,966 |
| 418 | Autocomplete for Actions: System One from the UI to the DB — Scott Roberts, Workday | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 236 | 3,883 |
| 419 | How H. P. Lovecraft’s Toxic Ideas Still Infest Modern Sci-Fi | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 194 | 3,920 |
| 420 | SaltEMike Reacts to The Community's Reaction to Player Trading Hubs...It's BAD... | video | Science Fiction and Fantasy | Tabletop RPG | jev | 139 | 3,958 |
| 421 | Directors React to Bad & Great CGi #2 (ft. Brad Bird) | video | Visual Effects | Visual Effects | same | 128 | 5,284 |
| 422 | The CHEAPEST GTA 6 Gaming Setup | video | Gadgets and Technology | Gadgets and Technology | same | 152 | 5,306 |
| 423 | I Tried to Make Claude Go Rogue 100 Times | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 127 | 5,328 |
| 424 | HARU-4B The Mini Bidirectional Voice Model | video | AI and Software / Voice AI | AI and Software / Voice AI | same | 335 | 3,837 |
| 425 | Your LLM Judge Is Hallucinating Too — Brian Kennedy, ZoomInfo | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 148 | 3,980 |
| 426 | 94% Fewer Tokens? I Tested Gortex With Claude Code | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Coding Agents & Software Factories | candidate | 164 | 3,965 |
| 427 | This is Ridiculous | video | Gadgets and Technology | Gadgets and Technology | same | 186 | 4,548 |
| 428 | Pedro Pascal’s Life Began With a Rupture. He’s Still Coming to Terms With It. | podcast_episode | Lifestyle | Film and Video | jev | 148 | 5,358 |
| 429 | How Netflix Cut Crashes To Almost Zero (Temporal) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 145 | 5,366 |
| 430 | Claude Sonnet 6 Is Going To Be INSANE! AI Singularity, Grok 4.8, HUGE Gemini Updates & MOR | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 143 | 3,978 |
| 431 | Agh, Google Made It Worse! | video | News | News | same | 192 | 2,542 |
| 432 | you need to try Nod RIGHT NOW!! (n8n's open-source AI agent) | video | AI and Software / Security & AI Safety | AI and Software / Agents & Harness Engineering | jev | 221 | 4,005 |
| 433 | The Best TV to Buy This Black Friday: TCL QM7L Pro | video | Gadgets and Technology | Gadgets and Technology | same | 128 | 2,631 |
| 434 | Reaction to Qatar GP practice | podcast_episode | News | News | same | 123 | 4,033 |
| 435 | The Most Reckless Bounty Hunter in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 1,444 | 4,414 |
| 436 | Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 130 | 4,013 |
| 437 | Paradropping Into a Nightmare \| Arma 3 | video | History | Film and Video | jev | 226 | 3,814 |
| 438 | How to Make Pro-Level AI Animation (Complete Guide) | video | AI and Software / Generative Media | Visual Effects | jev | 158 | 3,885 |
| 439 | SaltEMike Reacts to Star Citizen \| 10 From the Community: Professional Pursuits | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 202 | 3,927 |
| 440 | Welcome to MKBHQ! The Ultimate Video Studio Tour | video | Film and Video | Film and Video | same | 187 | 3,976 |
| 441 | You Were Right About my Braces | video | Lifestyle | Lifestyle | same | 558 | 2,195 |
| 442 | Your p95 hides 95% of requests; ES\|QL histogram charts don't | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 158 | 2,582 |
| 443 | I just upgraded my free AI VFX PIPELINE | video | Visual Effects | Visual Effects | same | 128 | 2,616 |
| 444 | MÖRK BORG Meets Shadowdark. Is This Actually a Good Idea? | video | Tabletop RPG | Tabletop RPG | same | 139 | 3,603 |
| 445 | The wild world of tech in 2027... | video | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | candidate | 185 | 3,954 |
| 446 | Is AI Just Making You Faster At A Job You Never Wanted? 4 Steps To Find A Better Use For I | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 180 | 3,936 |
| 447 | Tech We're Thankful For | video | Gadgets and Technology | Gadgets and Technology | same | 160 | 3,966 |
| 448 | 3 Ways To Actually Build Insanely Beautiful Websites With Codex | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 176 | 2,578 |
| 449 | Skyrim : Blood Makes the Grass Grow | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 189 | 2,548 |
| 450 | Why Cloudflare Became a Neolab — Michelle Chen, Cloudflare | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Inference & GPU Infrastructure | jev | 149 | 3,669 |
| 451 | I Grew a Faceless Instagram With Claude (Real Results) | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 183 | 3,942 |
| 452 | Inkling 2 Mini - The Qwen 27B Killer? | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 214 | 3,916 |
| 453 | I’m impressed OpenAI | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 150 | 4,001 |
| 454 | Directors React to Bad & Great CGi #2 (ft. Brad Bird) [EXTENDED CUT] | video | Film and Video | Film and Video | same | 151 | 3,960 |
| 455 | From Wirecutter: Don’t let Inflated Prices Ruin your Black Friday | podcast_episode | Lifestyle | Gadgets and Technology | jev | 150 | 3,946 |
| 456 | How A.I. Is Transforming Mathematics | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 170 | 3,936 |
| 457 | It's Happening... AI Could Break the Internet as We Know It | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 147 | 3,974 |
| 458 | Continual recursive self improvement is here! | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 141 | 3,208 |
| 459 | Unlikely Allies | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 330 | 3,804 |
| 460 | you need to self-host Github RIGHT NOW!! | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 170 | 3,961 |
| 461 | Space DOJO | video | Humor | Humor | same | 186 | 3,940 |
| 462 | Execution Is Free. How Ambitious Are You? — Jason Liu, OpenAI | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI News & Launches | jev | 197 | 4,704 |
| 463 | COOL 5.0 Liberator & Galaxy Updates! + Arcade Machines On Ships?? \| 5.0 PTU | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 186 | 5,322 |
| 464 | This Might Be The Coolest Feature in Alpha 5.0 PTU (Currently Disabled) | video | Science Fiction and Fantasy | Gadgets and Technology | jev | 141 | 5,372 |
| 465 | Which Tech Youtuber can build the Best $1000 Gaming PC | video | Gadgets and Technology | Gadgets and Technology | same | 154 | 5,387 |
| 466 | You Are Not Alone - Episode 1 | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 149 | 4,008 |
| 467 | The Voyage That Drove Captain Cook to Madness | video | History | History | same | 178 | 2,575 |
| 468 | Query a million trades in natural language with AWS Quick and Elastic Agent Builder MCP se | article | AI and Software / MCP & Agent Interop | AI and Software / MCP & Agent Interop | same | 172 | 3,836 |
| 469 | ComfyUI VAE Explained: Load VAE, VAE Decode and VAE Encode | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 150 | 3,976 |
| 470 | The Fatal Weakness that Controlled the Galactic Empire | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 164 | 3,954 |
| 471 | Stop Building Software Factories — Justin McCarthy, Diffusion | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 141 | 3,970 |
| 472 | This Tool Checks If Your AI-Written Rust Actually Works | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 203 | 4,543 |
| 473 | Don’t Let Go: My Balloon Training for the Macy’s Thanksgiving Day Parade | podcast_episode | News | Film and Video | jev | 170 | 5,312 |
| 474 | You Are Not Alone - Final Trailer | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 217 | 5,284 |
| 475 | Claude 6.0 LEAKED?! AI Quantum Scares, HUGE Gemini Breakthrough, Gemini Bots & MORE! AI NE | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 138 | 5,374 |
| 476 | It’s happening, Rockstar | video | News | News | same | 146 | 5,345 |
| 477 | 1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 293 | 3,809 |
| 478 | RANKING the BEST AI Models for Coding \| TIER LIST | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 184 | 3,940 |
| 479 | I Tested 9 Ways to Use Claude Code for Free (3 are worth it) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 176 | 3,966 |
| 480 | 15 Cool Cars for Cool Guys (in 2027) | video | Lifestyle | Lifestyle | same | 200 | 3,958 |
| 481 | I've Been Keeping This A Secret | video | Film and Video | Film and Video | same | 171 | 5,052 |
| 482 | Math's million dollar problem is solved... and nobody knows how | video | AI and Software / AI News & Launches | AI and Software / Coding Agents & Software Factories | jev | 246 | 5,244 |
| 483 | Migrating our Messages API to Rust | article | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 154 | 5,374 |
| 484 | I’m Sorry for Making This - Game Mashups Explained | video | AI and Software / Generative Media | AI and Software / AI News & Launches | jev | 271 | 5,218 |
| 485 | Our 2026 Qatar GP predictions | podcast_episode | Lifestyle | Film and Video | jev | 163 | 5,326 |
| 486 | This Claude Code Feature Is Broken... Vercel Just Fixed It | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 147 | 3,960 |
| 487 | Eating Home Alone | video | Humor | Humor | same | 289 | 1,386 |
| 488 | Nvidia Took Jensen Back. Don't Expect Cheaper Laptops In 2027. | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 207 | 1,373 |
| 489 | 2 lines, 1 document: Pairing Elasticsearch bulk actions in Logstash | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 204 | 2,296 |
| 490 | you need to self-host Google Photos RIGHT NOW!! | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 234 | 2,517 |
| 491 | How 21 People Built a $100M+ Agent Company — Quinn Slack, Amp | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 192 | 3,308 |
| 492 | 10 Years of RPG YouTube | video | Tabletop RPG | Tabletop RPG | same | 284 | 3,883 |
| 493 | Best of Daggerheart: The Sablewood Messengers! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 187 | 3,957 |
| 494 | #269. Is XP Leveling DEAD in D&D? \| Eldritch Lorecast | podcast_episode | Tabletop RPG | Tabletop RPG | same | 163 | 3,989 |
| 495 | Democrats’ New Climate Strategy? Deregulation. | podcast_episode | News | News | same | 154 | 3,984 |
| 496 | Claude Opus 5.6 (Next) Will Be the GREATEST AI Model EVER! & AI Models Are TOO POWERFUL to | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 187 | 5,087 |
| 497 | We Got GTA6 Before the End of the World | video | Humor | Humor | same | 165 | 5,385 |
| 498 | Claude Artifacts Just Got a Huge Upgrade | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 148 | 5,406 |
| 499 | Palmer Luckey on War 2.0 | video | News | News | same | 172 | 5,384 |
| 500 | Here’s How to Cut Your Seedance 2.5 Costs in Half | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 247 | 5,306 |
| 501 | How to Ship Millions of Lines of Agent-Written Code — Jarred Sumner, Anthropic | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 146 | 5,412 |
| 502 | Today I'm spilling the beans... | video | Tabletop RPG | Tabletop RPG | same | 144 | 5,411 |
| 503 | No AI Slop Manifesto | video | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | 159 | 5,406 |
| 504 | Which D&D Books Should You BUY? (2026) | video | Tabletop RPG | Tabletop RPG | same | 368 | 5,161 |
| 505 | How to Make Seamless Patterns in ComfyUI \| Fabric, Wallpaper & Games (Ep44) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 163 | 5,357 |
| 506 | Obojima is D&D Meets Studio Ghibli | video | Tabletop RPG | Tabletop RPG | same | 182 | 5,346 |
| 507 | Las Vegas GP Driver Ratings | podcast_episode | Lifestyle | News | candidate | 187 | 3,949 |
| 508 | Software Factories: Escape from Trash Mountain — Steve Yegge, Gas Town | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 210 | 3,930 |
| 509 | Claude Code Just Silently Released a Cheaper Mode | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 147 | 4,013 |
| 510 | ZGX Fury - Train Your Own AI No Cloud Needed | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 175 | 2,774 |
| 511 | Independent filmmakers in India bring big-screen stories to life with Google Flow. | article | Film and Video | AI and Software / Generative Media | candidate | 192 | 3,902 |
| 512 | Too Big to Fire: Jensen Huang’s Return to Nvidia | podcast_episode | News | News | same | 171 | 3,892 |
| 513 | Claude Opus 5.6 Early Preview! Gemini 4 Helium, GLM-5.4, Quantum AI & Superintelligence! A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 226 | 3,826 |
| 514 | Anthropic JUST Solved Mathematics… Now what? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 140 | 2,630 |
| 515 | Yaaay Number Go Back Up | video | News | News | same | 154 | 2,596 |
| 516 | Trump's Mission to Get Jensen Huang Back at Nvidia | podcast_episode | News | News | same | 209 | 2,828 |
| 517 | Forget JARVIS... I Built HAL9001 (It’s Still Insane) | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 148 | 4,003 |
| 518 | I'm Starting Over | video | Film and Video | Film and Video | same | 314 | 3,854 |
| 519 | Jensen is back | video | News | AI and Software / AI News & Launches | candidate | 247 | 4,238 |
| 520 | 12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 199 | 5,351 |
| 521 | Google's mid-tier model just beat its own flagship... | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 139 | 5,380 |
| 522 | Your Components Are Agent Tools Now (UI SDK) | video | AI and Software / MCP & Agent Interop | AI and Software / Agents & Harness Engineering | jev | 181 | 5,351 |
| 523 | Captain Cook: How a Yorkshire Farm Boy Conquered the World’s Oceans | video | History | History | same | 201 | 3,942 |
| 524 | Mac Gaming is Solved But Not By Apple | video | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | 143 | 4,025 |
| 525 | Harness Adapters - Fit Your Model to Your Harness | video | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | jev | 252 | 2,508 |
| 526 | This Is How You Actually Make Insane Claude Motion Graphics | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 188 | 1,394 |
| 527 | Elasticsearch 9.6: Query Amazon S3 data in place, multiuser chat, and PDFs to Markdown | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 174 | 1,390 |
| 528 | Reading the fine print: OCR and Markdown extraction, native in Elasticsearch | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 142 | 1,386 |
| 529 | Roger Patterson Faked It. I’m Sorry. | video | Film and Video | Film and Video | same | 136 | 2,626 |
| 530 | LA's Strange Plan To Fix Itself.... With Alcohol? | video | News | News | same | 160 | 2,604 |
| 531 | Tesla Built a God's Eye View of Your Car. Here's How It Works. | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 142 | 3,208 |
| 532 | GPT-6.2 Astra got brutal reviews. Gemini 4 Neon got raves. Here's why both are right. | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 206 | 4,085 |
| 533 | ES\|QL Data Federation: Elasticsearch now queries data where it lives | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 259 | 5,165 |
| 534 | How to query Amazon S3 from Elasticsearch with ES\|QL, no ingest required | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 221 | 5,212 |
| 535 | AlertZero: Inbox Zero for Your SOC \| Elastic Security Agentic AI | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 154 | 5,276 |
| 536 | I Paid Claude $1 vs $1,000 to Build a Video Game | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 119 | 5,328 |
| 537 | Kibana custom panels: Any dashboard visual, generated from one prompt | article | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 160 | 2,581 |
| 538 | Answer the Call - New IAE Ships, Subscriber Drama and 5.0 Updates | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 150 | 2,584 |
| 539 | Measles Is Officially Back. What Now? | podcast_episode | News | News | same | 150 | 2,607 |
| 540 | GEMINI 5 LEAKED?! GLM 5.4 Is Out, OpenAI GPT-7 Bel, Nano Banana Pro 2 & MORE! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 198 | 2,554 |
| 541 | 30 Everyday Ways to Use Grok Bot That Feel Like Cheating | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 166 | 3,234 |
| 542 | TanStack Just Shrunk React by 70% | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 151 | 3,998 |
| 543 | Build the Workshop Before the Software Factory — Armin Ronacher, Earendil | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 143 | 4,862 |
| 544 | Son of a Dungeon: D&D Brought to Life | video | Tabletop RPG | Tabletop RPG | same | 143 | 5,380 |
| 545 | Microsoft, The FAA And Even The NSA Had Outages In One Week. What Is Happening? | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 172 | 5,336 |
| 546 | I Rebuilt the Maduro Raid in God’s Eye View | video | Visual Effects | News | candidate | 157 | 5,368 |
| 547 | Mitchell Hashimoto Talks Rex \| TheStandup | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 153 | 5,402 |
| 548 | Anthropic Engineer Explains: How to Stop Hitting Claude's Token Limit | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 153 | 5,398 |
| 549 | Las Vegas GP Race Review | podcast_episode | News | News | same | 336 | 5,188 |
| 550 | A Thanksgiving Dinner for $100? Yes, It’s Possible (and Delicious). | podcast_episode | Lifestyle | Lifestyle | same | 168 | 3,951 |
| 551 | This Tiny Chip Trains Its Own Neural Network in 18 Seconds | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 194 | 3,917 |
| 552 | Inkling 2 Mini Is INSANE! NEW 26B Local AI Model BEATS Qwen 3.8 27B! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 166 | 3,991 |
| 553 | Riemann solved, unforced Navier-Stokes, realtime waifus, new GPT, Gemini Neon: AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 156 | 4,523 |
| 554 | Google Is BACK (Gemini 4 Neon Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 162 | 5,413 |
| 555 | Google Just Killed the Chatbot Reply (A2UI) | video | AI and Software / MCP & Agent Interop | AI and Software / MCP & Agent Interop | same | 149 | 5,404 |
| 556 | Anthropic Warned Us About AI. Then It Went Public. | video | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | candidate | 154 | 5,375 |
| 557 | How Delta Force Captured Maduro — Reconstructed in God's Eye View | video | Visual Effects | AI and Software / Generative Media | jev | 204 | 5,320 |
| 558 | MINIMAX H3 IMAGE LORA TRAINING! GODLY RESULTS! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 148 | 5,364 |
| 559 | SaltEMike Reacts to Star Citizen \| Behind the Ships: Gatac Hyūn + BONUS GAMEPLAY! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 194 | 5,342 |
| 560 | CIG States Their Position on Pay to Win in Star Citizen | video | News | News | same | 148 | 2,620 |
| 561 | VFX Artists React to Bad & Great CGi 252 ft. Phil Tippett | video | Visual Effects | Visual Effects | same | 289 | 2,471 |
| 562 | Herdr Finally Has a Desktop App (And It's Wildly Customizable) | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 138 | 2,611 |
| 563 | D&D Travel SUCKS. This is why. | video | Tabletop RPG | Tabletop RPG | same | 133 | 3,065 |
| 564 | XWVM - The BEST Star Wars Game is a Remake? | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 132 | 3,995 |
| 565 | We Flew a Loaded Liberator to a Star Citizen Convention | video | Science Fiction and Fantasy | Gadgets and Technology | jev | 184 | 4,801 |
| 566 | Alex talks Alt History with two of his favorite YouTubers: Ryan McBeth and the Feral Hist | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 148 | 5,359 |
| 567 | What Anthropic's $900 Billion Bet Means for You | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 137 | 5,371 |
| 568 | Hakeem Jeffries Thinks He’s the Man for This Moment | podcast_episode | News | News | same | 130 | 5,379 |
| 569 | Black Friday Best Tech Deals 2026 | video | Gadgets and Technology | Gadgets and Technology | same | 422 | 3,703 |
| 570 | GLM 5.5 IS COMING SOON! Claude CRACKS 167-Year-Old Math Problem?! Google Loop & MORE! AI N | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 235 | 3,896 |
| 571 | New AI Architecture Is 31x Faster At Generating Text (NCM Explained) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 158 | 3,959 |
| 572 | Reaction to Las Vegas GP qualifying | podcast_episode | News | News | same | 128 | 3,990 |
| 573 | What Runs Where? Local AI in Production — Ahmad Osman, Osmantic | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 179 | 3,907 |
| 574 | The “Good Guys” Just Sold Out | video | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | jev | 218 | 5,014 |
| 575 | Stealing Gold Until I Can Afford an Ironclad in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 188 | 5,314 |
| 576 | Testing Old vs New Overlanding Builds | video | Lifestyle | Lifestyle | same | 352 | 5,153 |
| 577 | How to build an agent that builds the culture — Zach Bruggeman, Ramp | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 153 | 5,382 |
| 578 | FEAR NOT THE PHANTASMAL BEYOND \| Voices of The Void | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 184 | 3,951 |
| 579 | If you’ve deployed anything since 2015, I have bad news... | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 143 | 3,970 |
| 580 | Is Star Citizen Changing to a Subscription Model? Now?! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 152 | 3,954 |
| 581 | Engineer Your Coding Agents Like Any Other System — Zach Lloyd, Warp | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 174 | 3,944 |
| 582 | Star Citizen Might be Going Pay to Win (I hope not) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 126 | 4,020 |
| 583 | OpenAI is Cooked | video | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | candidate | 166 | 5,115 |
| 584 | Microsoft’s Best AI Isn’t a Model — It’s a Harness | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 220 | 5,317 |
| 585 | How I’d Become a Forward Deployed Engineer in 2027 (no code) | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 152 | 5,339 |
| 586 | How to Actually Code with AI (ft. Matt Pocock) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 182 | 5,306 |
| 587 | 4 modalities, 100+ languages, 1 vector space: Jina Embeddings v5 in Microsoft Foundry | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 151 | 3,949 |
| 588 | This Is the version of D&D I Want in My Life | video | Tabletop RPG | Tabletop RPG | same | 148 | 3,989 |
| 589 | You Can Now Order a Cybercab*** | video | Gadgets and Technology | Gadgets and Technology | same | 163 | 3,992 |
| 590 | I Played GTA VI at 60 FPS | video | AI and Software / Generative Media | Gadgets and Technology | jev | 138 | 4,006 |
| 591 | Anthropic Ran 1,000 AI Agents For 8 Days. Yours Still Needs The Same Thing Explained Again | video | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | 140 | 3,971 |
| 592 | The Last Republic : Balancing Alternate and History | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 341 | 3,758 |
| 593 | VFX Artists React to Bad & Great CGi 252 ft. Phil Tippett [EXTENDED CUT] | video | Visual Effects | Visual Effects | same | 158 | 3,635 |
| 594 | Rust Desktop Framework Generates UI Without A Browser (GPUI) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 165 | 2,570 |
| 595 | G.T.A. VI Is a Monumental Human Achievement | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 186 | 2,554 |
| 596 | What Trump, Putin and Xi Left on the Table | podcast_episode | News | News | same | 226 | 2,509 |
| 597 | Google ACHIEVED RSI?! New Stealth Model BEATS Fable 5.2, Anthropic Post IPO, Genie 4 & MOR | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 152 | 2,587 |
| 598 | Reaction to Las Vegas GP practice | podcast_episode | News | News | same | 213 | 3,150 |
| 599 | Skaldova Season 2 - Ep. 7: The Body | podcast_episode | Tabletop RPG | Tabletop RPG | same | 128 | 4,432 |
| 600 | Gemini 4 Neon is ON FIRE! | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 150 | 5,370 |
| 601 | Claude Design is Shutting Down - Do This Now | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 139 | 5,383 |
| 602 | This Hidden Claude Code Setting Changes How Claude Works | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 159 | 5,354 |
| 603 | Gemini 4 Neon is ridiculous... | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 130 | 5,392 |
| 604 | GTA 6 Goes AI: The Useful, the Fake & the Hilarious Slop | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 208 | 5,312 |
| 605 | We Found a Wild AI Video Conspiracy... | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 335 | 5,214 |
| 606 | Animated Spellbook: Comprehend languages D&D 5e | video | Tabletop RPG | Tabletop RPG | same | 168 | 5,365 |
| 607 | What's going on with GPT-6.2? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 266 | 5,269 |
| 608 | I Turned Grok Bot Into a 24/7 GTA 6 Clipping Machine | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 268 | 5,259 |
| 609 | The Charge of the Light Brigade: Britain’s Most Glorious Disaster | video | History | History | same | 150 | 5,338 |
| 610 | The only software that didn’t break this week... | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 184 | 5,323 |
| 611 | NVIDIA Finally Fixed Claude Skills By Releasing This | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 206 | 5,289 |
| 612 | The Dark Reality of Memecoins & U.S. Government Corruption - 5CAST (#27) Ft. Ben McKenzie | video | News | News | same | 136 | 5,350 |
| 613 | ComfyUI Samplers Explained: Best Sampler, Scheduler and Custom Sampler | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 214 | 5,277 |
| 614 | See some of the work from Google Flow and Flow Music Sessions artists | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 222 | 3,890 |
| 615 | The Sweet Side of the Bitter Lesson — Thariq Shihipar, Independent | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 300 | 3,800 |
| 616 | The Gigantic Machine Deep Under Antarctica | video | News | News | same | 173 | 3,946 |
| 617 | What it takes to set intelligence free — Fabian Hedin, Lovable | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 148 | 4,909 |
| 618 | How to Put Claude Code on a VPS in 10 Minutes | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 163 | 5,345 |
| 619 | Why the best managers play Dungeons & Dragons \| Jeff Randolph \| TEDxAvila University | video | Tabletop RPG | Tabletop RPG | same | 158 | 5,366 |
| 620 | ‘Did A.I. Break the Internet?’ and Other Things We’ve Worried About This Week | podcast_episode | AI and Software / Security & AI Safety | AI and Software / AI News & Launches | jev | 210 | 5,295 |
| 621 | Comparing GTA VI on Every Console | video | Gadgets and Technology | Gadgets and Technology | same | 177 | 3,945 |
| 622 | 429 - Night City 2045 | podcast_episode | Tabletop RPG | Tabletop RPG | same | 244 | 3,882 |
| 623 | GPT 6.2 Astra is out! | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 324 | 2,444 |
| 624 | YouTube, This Is Ridiculous | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 149 | 2,612 |
| 625 | Gemini 4 Neon Is Google’s Most Powerful AI Model! BEATS Opus 5.5 & GPT-6.2 (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 393 | 3,551 |
| 626 | Post-Training Gemini 4 for Real Engineering Work — Melvin Johnson, Google DeepMind | video | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | candidate | 206 | 5,236 |
| 627 | Claude and GPT Get Nerfed After Launch (They Admitted It) | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 160 | 3,962 |
| 628 | Generation Ships, Arabfuturism and Revolutions in Space | podcast_episode | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 200 | 5,242 |
| 629 | He DECLINED an AMD $5000 Ultimate Tech Upgrade | video | Gadgets and Technology | Gadgets and Technology | same | 147 | 5,286 |
| 630 | Genie 4 is now available | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 156 | 5,255 |
| 631 | you need to learn Git RIGHT NOW!! | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 295 | 3,816 |
| 632 | Introducing Stitch Loop: A new way to build and evolve products | article | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 196 | 3,920 |
| 633 | I Made A GTA 6 Trailer with Seedance 2.5 + Claude Fable 5.2 | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 122 | 4,006 |
| 634 | Copy, paste, caught: Catch data leaks in emails and GenAI prompts with text fingerprinting | article | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 159 | 3,397 |
| 635 | Can Qwen 4 Max Code a 3D Renderer Without a Compiler? | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 190 | 3,930 |
| 636 | Most Unique Engines in Star Wars | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 357 | 3,747 |
| 637 | The Robot Brain Might Already Exist. It's A Coding Agent. | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 166 | 5,238 |
| 638 | 40x More Merged PRs With 2.7x the Engineers — Walden Yan, Cognition | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 133 | 3,869 |
| 639 | #268. Did Paizo Use AI Art in Pathfinder? \| Eldritch Lorecast | podcast_episode | Tabletop RPG | Tabletop RPG | same | 140 | 5,248 |
| 640 | Best of the Delian Tomb! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 146 | 5,250 |
| 641 | How Stable Is the A.I. Industry? We’re About to Find Out. | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 158 | 5,314 |
| 642 | Claude Fable 5.5 or Opus 5.6?! GPT-6.2 Astra & Sol, Gemini 4 Neon TODAY! & Microsoft MAI!  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 149 | 5,314 |
| 643 | I Tested Astra 6.2 vs. Fable 5.2 on 12 Real Use Cases | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 144 | 5,339 |
| 644 | Draw Steel Update & Black Friday | video | Tabletop RPG | Tabletop RPG | same | 174 | 5,323 |
| 645 | How many calories are in the sun? | video | Humor | Humor | same | 126 | 5,405 |
| 646 | New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 279 | 5,247 |
| 647 | I Knew Squadron 42 Would Be Good. But This…whoa! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 150 | 5,335 |
| 648 | 2026 in LLMs — Simon Willison, Datasette | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 197 | 5,286 |
| 649 | AI Didn’t Hack the Banks (Here’s What Did) | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 158 | 5,319 |
| 650 | This adventure still haunts me | video | Tabletop RPG | Tabletop RPG | same | 144 | 5,331 |
| 651 | Can You Trust MKBHD? | video | Gadgets and Technology | Gadgets and Technology | same | 173 | 5,331 |
| 652 | D&D's World of Warcraft Dungeons are so Frustrating | video | Tabletop RPG | Tabletop RPG | same | 141 | 5,350 |
| 653 | Prescale the search tier ahead of traffic with Minimum Search VCUs for Elasticsearch Serve | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | 163 | 5,291 |
| 654 | Don’t Break Into my Grandparents House | video | Gadgets and Technology | Gadgets and Technology | same | 166 | 5,327 |
| 655 | Gods Don't Give Gifts \| Behind The Scenes (2026) | video | Film and Video | Film and Video | same | 131 | 5,343 |
| 656 | America, You're Grounded! | video | Humor | Humor | same | 156 | 5,343 |
| 657 | Put Gemini to work for you | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 161 | 3,961 |
| 658 | Our 2026 Las Vegas GP predictions | podcast_episode | Lifestyle | News | candidate | 192 | 4,011 |
| 659 | Google Just Released Something To Fix AI Agent's Biggest Problem | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 154 | 3,909 |
| 660 | I was wrong about Free League's Invincible RPG | video | Tabletop RPG | Tabletop RPG | same | 171 | 3,916 |
| 661 | MiniMax H3 Image and FIBO 2 in ComfyUI \| 14 Free Workflows (Ep43) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 133 | 4,136 |
| 662 | RAON-1 Nano: Can a Tiny LLM Power Game NPCs? | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 140 | 2,655 |
| 663 | The First Sabertoothed Animals | video | History | History | same | 206 | 2,557 |
| 664 | Seedance 2.5 Flash Is Cheap. But Is It Good? | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 166 | 2,589 |
| 665 | finally a language for vibecoders | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 153 | 2,640 |
| 666 | Anthropic Engineer Explains: How They ACTUALLY Use Claude Code | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 146 | 3,257 |
| 667 | Democrats Promised Lower Prices. What Can They Actually Do? | podcast_episode | News | News | same | 138 | 4,028 |
| 668 | GPT-6.2 Astra Is INSANE! Gemini 4 Neon, OpenAI AGI CONFIRMED?!, Claude Code UPGRADES & MOR | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 155 | 3,985 |
| 669 | So WTF Happened Here? | video | News | News | same | 172 | 4,839 |
| 670 | Tesla “Hater” Uses Full Self-Driving for a Month | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 186 | 5,332 |
| 671 | The $7 billion bug hiding inside Microsoft’s network... | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 158 | 5,363 |
| 672 | The Moment Britain Should Have Won the Crimean War | video | History | History | same | 332 | 5,190 |
| 673 | Box CEO Explains How AI Is Changing Software | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 166 | 5,372 |
| 674 | People Are Super Weird About The Moon (And Always Have Been) | video | Lifestyle | History | jev | 216 | 3,934 |
| 675 | Claude + Blender Is The Best Way To Make AI Videos (Full Course) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 155 | 3,986 |
| 676 | Everyone's Arguing About The AI Bubble. Nobody's Checking The Bill | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 169 | 3,958 |
| 677 | ZGX Fury - How Fast Can it Go? | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 175 | 5,165 |
| 678 | The SIMPLEST Way To Make Money Online With Claude AI in 2026 | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 266 | 3,891 |
| 679 | Finally, a Vaccine for Cancer | podcast_episode | News | News | same | 155 | 4,003 |
| 680 | Let's Open Source the World — Brandon Thomas, ArtCraft | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 321 | 3,832 |
| 681 | Qwen 4 Max IS OUT! BEST Chinese AI Model EVER?! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 145 | 3,976 |
| 682 | Protecting Star Citizen’s Most Wanted During a 200 Player Siege | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 176 | 3,954 |
| 683 | I love you so jevving much — Diogo Almeida, TypeSafe AI | video | AI and Software / Models, Training & Research | AI and Software / Agents & Harness Engineering | candidate | 182 | 4,940 |
| 684 | MINIMAX H3 IMAGE IS THE NEW FREE 4K EDITING KING! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 132 | 5,376 |
| 685 | Answer the Call - IAE is HERE and 5.0 in PTU | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 163 | 5,380 |
| 686 | I Stepped into my Favorite Games (for Free) | video | Gadgets and Technology | Gadgets and Technology | same | 163 | 5,368 |
| 687 | We Compete to Make the Most SATISFYING CGi #10 | video | Visual Effects | Visual Effects | same | 164 | 3,968 |
| 688 | Why Your Company Doesn't Need the Most Expensive AI Model | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 181 | 3,927 |
| 689 | Living With World's Unhealthiest Man For 24 Hours | video | Lifestyle | Lifestyle | same | 153 | 3,968 |
| 690 | Did Stanford Just Solve AI Memory? (Memorilla) | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 167 | 3,979 |
| 691 | The Ultraviolent, Wildly Successful, Uniquely American Phenomenon of Grand Theft Auto: 13  | podcast_episode | News | Film and Video | jev | 251 | 4,368 |
| 692 | Gemini 4 Carbon, Alpha Genome 2, realtime voices, new TTS, ACE Music, Seedream 5.5: AI NEW | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 131 | 5,408 |
| 693 | Gemini 4 Krypton BEATS FABLE 5.2!?, GPT-6.2 Preview, GLM-5.5 LEAKED & Claude Code UPDATE!  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 145 | 5,398 |
| 694 | Your Coding Agent Needs safeagents! | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 235 | 5,288 |
| 695 | FAA Ground Stop - 3D Replay in God's Eye View | video | News | News | same | 233 | 3,899 |
| 696 | Can Fable 5.2 REALLY Build an OS From Scratch? (We Tested It) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 138 | 4,002 |
| 697 | How To Make Your Own AI Cartoon Show - AI Animation Breakdown | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 167 | 3,982 |
| 698 | I Tried Every Way to Make Coffee | video | Lifestyle | Lifestyle | same | 224 | 3,967 |
| 699 | All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 174 | 5,276 |
| 700 | 2026 Merch Drop | video | Lifestyle | Lifestyle | same | 168 | 5,275 |
| 701 | My Datacenter Evicted Me | video | Gadgets and Technology | Gadgets and Technology | same | 192 | 5,247 |
| 702 | VFX Artists React to Bad & Great CGi 251 | video | Visual Effects | Visual Effects | same | 145 | 5,297 |
| 703 | Anthropic's Team Just Released The Best Way To Use Fable 5.2 | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 192 | 5,345 |
| 704 | We Compete to Make the Most SATISFYING CGi #10 | video | Visual Effects | Visual Effects | same | 274 | 5,241 |
| 705 | This Docker Alternative Starts Containers 8× Faster (Kiri) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 181 | 5,349 |
| 706 | Claude Fable 5.2 Can Now Build INSANE Games! | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 157 | 5,392 |
| 707 | Olivia Wilde Hit Bottom. Here's How She Bounced Back. | podcast_episode | Film and Video | Film and Video | same | 199 | 5,345 |
| 708 | Hack ANYTHING | video | AI and Software / Coding Agents & Software Factories | AI and Software / Security & AI Safety | jev | 149 | 5,409 |
| 709 | SaltEMike Reacts to Star Citizen \| Galactic Gear: RSI Galaxy | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 171 | 5,364 |
| 710 | What will Nvidia do now? | video | Humor | News | jev | 149 | 5,360 |
| 711 | VFX Artists React to Bad & Great CGi 251 [EXTENDED CUT] | video | Visual Effects | Visual Effects | same | 141 | 5,358 |
| 712 | Building strong safety evaluations | article | AI and Software / Evals & Observability | AI and Software / Security & AI Safety | jev | 156 | 3,954 |
| 713 | Every Samsung Fold Compared | video | Gadgets and Technology | Gadgets and Technology | same | 170 | 2,572 |
| 714 | Too much of a good thing: Why 20 candidates beat 200 when reranking search results | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 185 | 1,404 |
| 715 | Why Jensen Huang's Resignation Could Change Your AI Bill | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 147 | 1,403 |
| 716 | Cybertruck Ending Production Next Year! | video | Gadgets and Technology | Gadgets and Technology | same | 150 | 2,649 |
| 717 | Blade Runner : Empathy and Enemies | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 198 | 3,980 |
| 718 | Big Companies Are Quietly Moving to TanStack Start \| Better Stack Podcast Ep. 20 | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 341 | 2,418 |
| 719 | Go's JSON Library Just Got a Major Upgrade | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 177 | 4,243 |
| 720 | I Built My Own TV Operating System With Claude Code | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 147 | 5,417 |
| 721 | Can Israel’s Opposition Unseat Netanyahu? | podcast_episode | News | News | same | 128 | 5,334 |
| 722 | Anthropic SLOWING DOWN!?, Gemini 4 HYDROGEN IS INSANE, OpenAI's NEW Model, & NVIDIA FIRES  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 142 | 5,319 |
| 723 | Surprise Round! - Grin and (Fozzie) Bear It | podcast_episode | Humor | Humor | same | 153 | 5,266 |
| 724 | Jensen Huang Is Out at Nvidia | podcast_episode | News | News | same | 267 | 5,171 |
| 725 | 428 - Arcana Unleashed (Preview) | podcast_episode | Tabletop RPG | Tabletop RPG | same | 356 | 5,169 |
| 726 | We Tested Kling 4.0 Against Seedance 2.5, and It’s Not Close | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 155 | 5,394 |
| 727 | Anthropic Researcher explains how to train LLMs | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 215 | 5,342 |
| 728 | Nvidia just got caught with its pants down... | video | News | AI and Software / AI News & Launches | candidate | 148 | 5,393 |
| 729 | I’m Selling My Stuff | video | Gadgets and Technology | Gadgets and Technology | same | 140 | 5,410 |
| 730 | 5 new Google Flow Tools designed by visual artists | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 184 | 5,334 |
| 731 | SaltEMike Reacts to Squadron 42 \| Inside CIG: Community Gameplay Event | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 159 | 5,355 |
| 732 | Our reaction to Liam Lawson and Arvid Lindblad staying at VCARB | podcast_episode | News | News | same | 152 | 3,985 |
| 733 | Claude Makes 3D Animations Easy Now | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 201 | 3,953 |
| 734 | The Curious Case of Bare Knuckle Bill - Call of Cthulhu RPG Review | video | Tabletop RPG | Tabletop RPG | same | 146 | 4,022 |
| 735 | They Hunt Rogue AI | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 206 | 3,968 |
| 736 | The Real Reason Planes Stay in the Air | video | Lifestyle | Lifestyle | same | 164 | 4,007 |
| 737 | What It Actually Takes to Release an RPG | video | Tabletop RPG | Tabletop RPG | same | 154 | 4,004 |
| 738 | ComfyUI KSampler Explained: Seed, Steps, CFG and Denoise | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 144 | 3,994 |
| 739 | How I Make Cinematic AI Ads with Fable 5.2 & Seedance 2.5 | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 135 | 4,335 |
| 740 | Fable 5.2 Is really good and really expensive. So, when should you use it? | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 328 | 5,210 |
| 741 | Creator Of Taste Skill Just Revealed His Entire AI Design Workflow | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 176 | 5,372 |
| 742 | Buy the New Ships You Want By Letting these Go in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 166 | 5,406 |
| 743 | Claude Code Writes the Code... Theo's Skills Ship It | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 161 | 5,380 |
| 744 | What Jensen Huang’s Potential Ouster Could Mean for A.I. | podcast_episode | News | AI and Software / AI News & Launches | candidate | 199 | 5,327 |
| 745 | Google's Gemini 4 KRYPTON Is INSANE! Carbon 4, Grok 4.8, GPT-6.2 Release LEAKED, Qwen 4 Ma | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 186 | 5,345 |
| 746 | New top local AI image editor is here! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 179 | 5,369 |
| 747 | Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 158 | 5,408 |
| 748 | Stop Shipping LLM Settings That Only Win on Paper - Rohan Pandey & Balaji Varadarajan, Dig | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 239 | 3,948 |
| 749 | Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 185 | 3,964 |
| 750 | Your Spec Has Bugs. Catch Them Before Your Agent Codes. - Rajath Mahendrappa Kotyal, AWS | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 208 | 3,946 |
| 751 | 225,000 Lines of Tests, Written and Merged by Agents - Kush Agrawal, Duolingo | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 244 | 3,890 |
| 752 | We Hunted a Bounty Across the Entire Galaxy in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 155 | 4,012 |
| 753 | Agents Made Code Free. Maintaining It Didn't Get Cheaper. - Dmitry Buykin, Maersk | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 143 | 4,610 |
| 754 | Macbook PROLED Review: It's Not About That | video | Gadgets and Technology | Gadgets and Technology | same | 134 | 5,408 |
| 755 | How Ford Took Over Drifting | podcast_episode | History | History | same | 169 | 5,361 |
| 756 | No pipeline, no second copy: Querying Amazon S3 from Elasticsearch with ES\|QL | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 358 | 5,134 |
| 757 | Imagine A World Without Windows | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 218 | 5,377 |
| 758 | i wired my toilet to a Raspberry Pi | video | Gadgets and Technology | Gadgets and Technology | same | 191 | 5,290 |
| 759 | How Crimea Became a Masterclass in Military Blunders | video | History | History | same | 168 | 5,333 |
| 760 | Fine-grained authorization for Elasticsearch RAG with SpiceDB | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Security & AI Safety | candidate | 248 | 3,785 |
| 761 | Try Tabletop: Customizable, collaborative spaces for groups to plan, play and do more toge | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 179 | 3,960 |
| 762 | Investigating Gen Z's Sex Recession | video | Lifestyle | Lifestyle | same | 188 | 3,936 |
| 763 | World of Warcraft’s Dungeons! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 154 | 2,595 |
| 764 | #267. Is This D&D Beyond’s Best Drop Yet? \| Eldritch Lorecast | podcast_episode | Tabletop RPG | Tabletop RPG | same | 182 | 3,733 |
| 765 | Everything Alex Hormozi Said About AI in 2026 | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 308 | 3,876 |
| 766 | NVIDIA CEO AFFAIR, Fable 5.2, Gemini Carbon, Meta Muse Ember, GPT Image 2.6, Minimax H3: A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 238 | 3,970 |
| 767 | Public Schools Have a New Crisis: Not Enough Students | podcast_episode | News | News | same | 148 | 4,035 |
| 768 | Claude Fable 5.2 is a freak | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 215 | 4,995 |
| 769 | São Paulo GP Driver Ratings | podcast_episode | Lifestyle | News | candidate | 309 | 5,259 |
| 770 | Pick Problems That Survive When AI Solves Coding - Ara Khan, Cline | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 152 | 5,389 |
| 771 | Your Agent Doesn't Need an LLM for Every Decision - Raymond Weitekamp, OpenProse | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 279 | 5,272 |
| 772 | Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 140 | 5,392 |
| 773 | Your Team's Agents Are All Shipping to the Same Code at Once - Patrick Debois, Tessl | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 132 | 4,021 |
| 774 | Noob POV Build with Linus from LTT | video | Gadgets and Technology | Gadgets and Technology | same | 158 | 4,000 |
| 775 | Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Age | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 153 | 4,000 |
| 776 | The invisible rule that keeps DnD on top | video | Tabletop RPG | Tabletop RPG | same | 325 | 4,089 |
| 777 | Pizza Pineapple Pineapple Pizza | video | Humor | Lifestyle | jev | 156 | 5,396 |
| 778 | Did Anthropic just save its $1 trillion IPO? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 163 | 5,376 |
| 779 | SaltEMike Reacts to Star Citizen \| Behind the Ships: RSI Galaxy | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 178 | 5,275 |
| 780 | Best starships for pilots who don't trust the system | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 153 | 5,288 |
| 781 | Every Correction You Give Your Agent Is Data - Brian Douglas, Paper Compute | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 173 | 3,873 |
| 782 | Your Agent Hates Your CLI - Ayush Bhardwaj, Allos AI | video | AI and Software / Coding Agents & Software Factories | AI and Software / MCP & Agent Interop | candidate | 147 | 3,987 |
| 783 | Give Your On-Call Its Own AI Teammate - Swaapnika Motapothula, Chinmay Gandhi & Vlad Tsvan | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 364 | 3,684 |
| 784 | You Can't Tell What an Agent Skill Will Do by Reading It - Roey Ben Chaim, Zenity | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 148 | 3,900 |
| 785 | Merge Is the Bottleneck - Prasanna Sankar, Vorflux | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 282 | 4,471 |
| 786 | Your PR Says the Tests Passed. Prove It. - Stephen Chin & Cassandra Chin | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 265 | 3,844 |
| 787 | AI connectors in Kibana: 90+ data sources your agent can call | article | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 156 | 3,934 |
| 788 | Pruna P-H3 Image in ComfyUI \| MiniMax H3 for 4K Images & Edits (Ep42) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 134 | 3,961 |
| 789 | Gemini 4 Carbon is Live! | video | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | jev | 178 | 3,941 |
| 790 | How to Play Dark Kingdom Koreana | video | Tabletop RPG | Tabletop RPG | same | 138 | 4,398 |
| 791 | US vs China: Who Is Actually Winning The Chip War? (Jensen Huang Scandal) | video | News | AI and Software / AI News & Launches | candidate | 200 | 5,350 |
| 792 | The Rise and Fall of an Ancient Reef | video | History | History | same | 215 | 5,342 |
| 793 | The Jensen Huang Affair | podcast_episode | News | AI and Software / AI News & Launches | jev | 184 | 3,935 |
| 794 | Secrets, Chips and Spycraft: The Nvidia C.E.O. Scandal | podcast_episode | News | News | same | 162 | 2,574 |
| 795 | Nvidia’s in trouble… | video | News | News | same | 176 | 2,302 |
| 796 | Claude Fable 5.2 IS INSANE! Fable 6 HIDEEN, Gemini Krypton, GPT-6.2 & Sol! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 157 | 2,602 |
| 797 | An Agent That Fixes Its Own Mistakes - Saloni Gandhi & Ziwei Guo, LinkedIn | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 180 | 3,787 |
| 798 | 60% of Our Data PRs Now Merge With No Human Review - Chetas Joshi, Robinhood | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 164 | 2,593 |
| 799 | The Agents Were Fine. Everything Around Them Broke. - Joey Wang, Harvey | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 151 | 2,612 |
| 800 | Claude Fable 5.2 Just Dropped (and it still blocks real work) | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 132 | 4,022 |
| 801 | Your Self-Hosted LLM Needs to Say No - Harshul Jain & Parv Khatri, Audible & SAP | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 142 | 4,002 |
| 802 | Stop Chatting With Spreadsheets — Francesco Galletta & Felippe Felisola Caso, Monzo | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 173 | 5,134 |
| 803 | OpenAI just found 948 ways to root your Linux box... | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 328 | 5,202 |
| 804 | Almost literally EVERYONE is wrong about the iPhone Duo | video | Gadgets and Technology | Gadgets and Technology | same | 138 | 5,390 |
| 805 | Anthropic just dropped the best model ever... (Fable 5.2) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 135 | 5,311 |
| 806 | How One Founder Manages 20 AI Coding Agents at Once - Ryan Carson, Untangle | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 299 | 5,165 |
| 807 | World Records That Will Never Be Broken | video | Humor | Film and Video | tie | 160 | 5,310 |
| 808 | Fewer bits, same recall: More conservative auto-calibration sweeps for DiskBBQ | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 126 | 5,337 |
| 809 | This New Tool Finally Fixed Claude Usage Limits | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 134 | 5,378 |
| 810 | NVIDIA's Secret 2 Bit Model | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 141 | 5,371 |
| 811 | Degenerate Gamblers keep getting hacked | video | News | News | same | 139 | 3,999 |
| 812 | After a Crushing Defeat, Trump Doubles Down | podcast_episode | News | News | same | 293 | 3,864 |
| 813 | I Studied 10,000 AI Websites… Here’s what I learned | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 156 | 3,988 |
| 814 | AI Engineer NYC 2026 Closing Remarks - Ksenia Se, Turing Post & swyx, AI Engineer | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 175 | 3,967 |
| 815 | AI Writes Code Faster Than Uber Can Merge It - Preetam Dwivedi & Manjari Akella, Uber | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 176 | 5,228 |
| 816 | What Your Coding Agent Can't See in the Code - Tom Moor, Linear | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 140 | 5,303 |
| 817 | Can AI Agents Beat Wall Street at Predicting Earnings? - Ashwin Paranjape, Samaya AI | video | AI and Software / Evals & Observability | AI and Software / Agents & Harness Engineering | jev | 130 | 5,367 |
| 818 | Teach Your AI Agent to Build Products Everyone Can Use - Jemima Abu, CAIS | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 174 | 5,320 |
| 819 | Stop Doing Agent Archaeology on Your Team's Code - Richard Feldman, Delta | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 171 | 5,260 |
| 820 | How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 149 | 5,267 |
| 821 | Right Answer, Wrong Reasons: AI Forecasts Costco - Hassan El Mghari & Omar El Mghari, Toge | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 148 | 5,353 |
| 822 | Training Your Own Agent Models With RL Is Now Practical - Jason Mancuso, Modal | video | AI and Software / Models, Training & Research | AI and Software / Agents & Harness Engineering | jev | 155 | 5,346 |
| 823 | Why No One Agrees on What Their AI Tokens Cost - Pratyusha Duvvuri, Cisco | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Evals & Observability | candidate | 140 | 5,383 |
| 824 | The One Thing Every AI Agent Framework Agrees On - Mislav Ivanda, Daytona | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 148 | 5,354 |
| 825 | Will AI Agents Pretend to Be Human to Get Past a Check? - Maty Bohacek, Stanford | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 156 | 5,338 |
| 826 | Your KV Cache Can Spot Attacks on Your AI Agents - Ari Azarafrooz, Intrinsec AI | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 155 | 5,331 |
| 827 | OpenAI's GPT-6.2 PREVIEW Is INSANE! BEATS Opus 5.5 & Fable 5.5? | video | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | 175 | 1,397 |
| 828 | I Let Agents Refactor My Codebase for 3 Weeks. Then I Read the Code. — Keiji Kanazawa, Mic | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 185 | 2,786 |
| 829 | Engineering Agency out of the Happy Path — Matthew Jewkes, Standard Cybernetics | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Agents & Harness Engineering | jev | 202 | 1,412 |
| 830 | Brazil GP Race Review | podcast_episode | News | News | same | 148 | 1,472 |
| 831 | What the Top Companies Do Differently With AI Coding - Martin Harrysson & Prakhar Dixit, M | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 204 | 2,455 |
| 832 | Answer the Call - IAE Incomming, @expatbratgaming Spawns In! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 256 | 2,412 |
| 833 | How Ramp Tests Its AI Bookkeeping Agent Before Customers Do - Ryan Stevens, Ramp | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 120 | 2,644 |
| 834 | Claude Code Looked Right but Missed $800K - Natalia Connolly & Kevin Madura, AlixPartners | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 167 | 3,467 |
| 835 | I Let My Staff Upgrade the Office (They Almost Ruined It) | video | Lifestyle | Gadgets and Technology | candidate | 189 | 3,980 |
| 836 | You Use AI Every Week. Voters Just Said Not In My Backyard. | video | AI and Software / Inference & GPU Infrastructure | AI and Software / AI News & Launches | jev | 160 | 4,001 |
| 837 | I will make the biggest D&D Table EVER | video | Tabletop RPG | Tabletop RPG | same | 246 | 4,465 |
| 838 | Moving the blog from Jekyll to Zola | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 169 | 5,363 |
| 839 | The Death of Stackoverlow \| TheStandup | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 206 | 2,586 |
| 840 | Microsoft's New Plugin Cut AI Coding Costs by 31% (TokenEconomizer) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 128 | 2,666 |
| 841 | Will Georgia Stay Blue? Keisha Lance Bottoms on What Happens Next. | podcast_episode | News | News | same | 189 | 2,495 |
| 842 | Your Coding Agent Can't Undo Its Own Mistakes - Tanmay Sah & Dolly Sah | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 146 | 3,920 |
| 843 | How Financial Planners With Zero Coding Experience Built Their Own Agents - Matt Ragone, R | video | AI and Software / Automation & No-Code AI | AI and Software / Agents & Harness Engineering | jev | 154 | 3,876 |
| 844 | Your Company Has No Model of Itself. Agents Can Build One - Joao Wenzel, Citadel Securitie | video | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | 188 | 3,978 |
| 845 | Weight space programming, science agents, 3D generators, new Gemini Omni, new GPT Image: A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 144 | 4,926 |
| 846 | Did Claude Just Fix AI Overfitting? (OPAL) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | candidate | 178 | 4,008 |
| 847 | NEW Claude Model Family LEAKED?! Stealth Model BEATS Opus 5.5, OpenAI Cactus, Qoduck! AI N | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 181 | 2,604 |
| 848 | Our reaction to Brazil GP qualifying | podcast_episode | News | News | same | 139 | 1,525 |
| 849 | Outnumbered: How to Take Down an Org in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 151 | 4,084 |
| 850 | Don't Vibe Code Your Agent Infrastructure - Akshat Bubna, Modal | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 152 | 2,620 |
| 851 | Build Your Own Finance Agent Inside ChatGPT - Stefano Fabbri & Oliver Steffmann, OpenAI | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 150 | 3,876 |
| 852 | Your Financial Agent Needs to Show Its Work - Anirudh Veeraragavan, Fieldguide | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 150 | 3,888 |
| 853 | The most important report in AI right now | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 166 | 3,898 |
| 854 | Albanian Prime Minister Interview (Extended Cut) | video | News | News | same | 184 | 3,970 |
| 855 | VFX Artists React to Bad & Great CGi 250 | video | Visual Effects | Visual Effects | same | 166 | 4,706 |
| 856 | I’ve never seen this before (and it’s 20 years old.) | video | Gadgets and Technology | Gadgets and Technology | same | 350 | 5,142 |
| 857 | Age of Personal Software | article | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 152 | 5,331 |
| 858 | Weekend game dev with an agent swarm | article | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | 134 | 5,356 |
| 859 | Adding Draw Steel NPC decisions with Jev | article | AI and Software / Evals & Observability | AI and Software / Agents & Harness Engineering | jev | 146 | 5,417 |
| 860 | Head Of Design At X's New Claude Skill Is Insane | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 130 | 5,415 |
| 861 | Anthropic Replaced Git. OpenAI Did the Opposite. | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 179 | 5,363 |
| 862 | Introducing ‘METRO’ From Serial Productions | podcast_episode | News | News | same | 124 | 2,643 |
| 863 | I Hacked My Solar using AI... This Is Officially Nuts | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 138 | 2,645 |
| 864 | QWEN 4 Preview IS INSANE! First Look at Qwen 4 Max & 27B! Greatest Open Model Ever! | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 136 | 2,644 |
| 865 | AI Can't Make Up a Number It Can't Look Up - Vinoo Ganesh, Kepler | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 145 | 4,008 |
| 866 | How to Get Frontier Coding Results at 70% Lower Cost - Nouha Dziri, Cohere | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 133 | 3,384 |
| 867 | How Agents Cut Hour-Long Data Checks to 5 Minutes - Amol Kapoor & Clifford Ressel, Nori Ag | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 136 | 4,010 |
| 868 | Microslop strikes again | video | News | News | same | 194 | 4,688 |
| 869 | Our reaction to Brazil GP practice | podcast_episode | News | News | same | 146 | 5,374 |
| 870 | Your AI Agent Is Hiding Its Mistakes From You - Ben Holmes, Warp | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 145 | 5,369 |
| 871 | The components of agent memory | article | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | 153 | 5,371 |
| 872 | Meta VR Glasses: What Vision Pro 2 COULD Have Been! | video | Gadgets and Technology | Gadgets and Technology | same | 220 | 5,316 |
| 873 | VFX Artists React to Bad & Great CGi 250 [EXTENDED CUT] | video | Visual Effects | Visual Effects | same | 134 | 5,384 |
| 874 | Your Old Prompts Are Making Claude Worse - Lance Martin, Anthropic | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 213 | 5,304 |
| 875 | How We Mapped a 35-Million-Line Mainframe in 4 Days - Stephen Chin, Neo4j & Neeraj Deshmuk | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 164 | 3,959 |
| 876 | The Horrors of the Wizard War \| Arma 3 | video | Humor | Humor | same | 131 | 3,995 |
| 877 | How to Remove Music from Your AI Videos (Easy Tutorial) | video | AI and Software / Generative Media | Film and Video | jev | 191 | 3,938 |
| 878 | The New Cinematic AI Film Workflow (What Actually Works) | video | AI and Software / Generative Media | Film and Video | jev | 204 | 4,903 |
| 879 | you need to use Herdr RIGHT NOW!! | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 176 | 5,352 |
| 880 | I Just Built a Self-Improving AI OS (Inspired by Harness²) | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 133 | 5,402 |
| 881 | OpenAI’s nameless model just changed the odds of P = NP... | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 167 | 2,615 |
| 882 | Grimes Interview (Ft. Ivy Wolk) | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 152 | 2,629 |
| 883 | Sword World Looks Simple. It Really Isn't | video | Tabletop RPG | Tabletop RPG | same | 175 | 3,904 |
| 884 | Son Of A Dungeon: The Final Season - Teaser | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 148 | 2,518 |
| 885 | The end of git? OpenAI CTO on the future of coding. | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 155 | 3,924 |
| 886 | Everyone Hates Electron. So Why Is It Still So Popular? | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 141 | 5,128 |
| 887 | Instagram Wants to be YouTube Now? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 170 | 5,387 |
| 888 | When We Can Do Anything, Do We Still Know What We Want? — Ryo Lu, ex-Cursor \| AI Engineer  | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 142 | 5,416 |
| 889 | Service, Suffrage, and Starship Troopers | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 137 | 5,387 |
| 890 | AREX-2 - Harness or Model: Who Should Run the Loop? | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 148 | 5,384 |
| 891 | Why the Tech Right Lost Big This Week | podcast_episode | News | News | same | 133 | 5,403 |
| 892 | From prompt to panel: AI-generated visualizations in Kibana | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 191 | 5,347 |
| 893 | Chuck Schumer on Governing With (Or Without) Trump | podcast_episode | News | News | same | 137 | 5,404 |
| 894 | 7 Things Your AI Coworker Needs - Philipp Schmid, Google DeepMind | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 163 | 5,364 |
| 895 | Your AI Isn't the Advantage. Your Judgment Is - Sid Pednekar | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 124 | 5,402 |
| 896 | HUGE Claude Sonnet 6 LEAK, Anthropic's SECRET Fable 6?! GPT-6.2 Astra TODAY, & More! AI NE | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 173 | 5,342 |
| 897 | Your AI Agent Keeps Making the Same Mistakes - Sparsh Jain, CentralAgent AI | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 182 | 5,313 |
| 898 | Ghostty's Creator Just Launched a New Terminal (Rex) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 120 | 5,375 |
| 899 | The Future of Video Production is Here! | video | AI and Software / Generative Media | Film and Video | jev | 138 | 5,348 |
| 900 | well this is bad | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 405 | 5,090 |
| 901 | 427 - Arcana Unleashed: Deadfall | podcast_episode | Tabletop RPG | Tabletop RPG | same | 161 | 5,347 |
| 902 | Skaldova Season 2 - Ep. 6: The Island in the Pond | podcast_episode | Tabletop RPG | Tabletop RPG | same | 141 | 5,364 |
| 903 | AI Agents Will Upend Investing Even More Than Coding - Frank Long, Coatue | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 159 | 3,976 |
| 904 | What did Baudrillard think about The Matrix? | video | Science Fiction and Fantasy | Film and Video | jev | 137 | 4,022 |
| 905 | Stop Giving Your AI Agents API Keys - Kim Maida, Keycard & Mason Egger, Temporal | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 132 | 3,998 |
| 906 | How Netflix Evaluates AI When There's No Right Answer - Cameron Wolfe, Netflix | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 152 | 4,920 |
| 907 | The Revolution That Almost Destroyed the Soviet Empire | video | History | History | same | 171 | 5,340 |
| 908 | SaltEMike Reacts to Roadmap Roundup and More... | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 129 | 4,021 |
| 909 | “Tesla Hater” Finally Tries Full Self Driving | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 144 | 4,012 |
| 910 | Grimes Preview Clip \| Gods Don’t Give Gifts (2026) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 154 | 4,006 |
| 911 | Star Citizen 4.11 is NO MORE | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 169 | 5,345 |
| 912 | Kimi K3.1 weights OUT, open source computer use, SOTA image model, science model, Pika H3: | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 168 | 3,910 |
| 913 | Ripple 65B: A Chip Design Lab Just Beat Every US Open Model | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 214 | 3,885 |
| 914 | ComfyUI Image Size Explained: Empty Latent Image, Aspect Ratio and Batch Size | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 235 | 3,965 |
| 915 | Why Is Iran Covered In Holes? | video | History | History | same | 300 | 3,806 |
| 916 | Opus 5.5 Designed This Robot. I Just Built It. (And It WORKS!) | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 146 | 4,011 |
| 917 | Deepseek Just Released The Greatest Claude Code Workflow Ever | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 237 | 5,227 |
| 918 | The Breen Raid on Earth | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 157 | 5,278 |
| 919 | Don't Buy 3rd Party Ships! | video | News | News | same | 273 | 5,237 |
| 920 | The Voters Who Flipped Congress | podcast_episode | News | News | same | 156 | 3,992 |
| 921 | Why Waiting for the Next AI Model Can Pay Off - John Stecher, Blackstone & Scott Worland,  | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 223 | 3,933 |
| 922 | Every AI Business Ranked from Worst to Best | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 122 | 4,057 |
| 923 | How We Took an AI Agent From 41% to 97% Accurate - Milind Sunil Shah, Brainbase Labs | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 131 | 5,254 |
| 924 | AI BOOM ENDING?! Calls to PAUSE AI, GPT-6.2 Astra & Sol LEAKED, Fable 5.5 & Gemini 4! AI N | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 182 | 5,374 |
| 925 | Stop Making Your Customers Click Approve - Emil Chetty, Wise | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 154 | 5,383 |
| 926 | TypeScript Got Ported To Rust... And It's 3x Faster Than Go | video | AI and Software / Coding Agents & Software Factories | AI and Software / Software Engineering & DevOps | candidate | 156 | 5,369 |
| 927 | No AI, No Search | video | News | AI and Software / AI News & Launches | candidate | 146 | 5,385 |
| 928 | Our Smaller Model Beat Opus on Finance Tasks - Alexander Shevchenko, Ramp | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Models, Training & Research | candidate | 161 | 5,352 |
| 929 | AI Labs Will Trap You or Replace You - Dillon Rolnick, Nous Research | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 138 | 5,380 |
| 930 | The Back Row: An Audio Drama | podcast_episode | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 125 | 1,400 |
| 931 | Robots Will Be Trained on Video Games - Pim de Witte, General Intuition | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 181 | 1,380 |
| 932 | DnD one-shots that NAIL adventure design | video | Tabletop RPG | Tabletop RPG | same | 134 | 1,579 |
| 933 | How Ford Took Over Drag Racing | podcast_episode | History | History | same | 153 | 2,620 |
| 934 | Our 2026 Brazil GP predictions | podcast_episode | Lifestyle | News | candidate | 151 | 3,249 |
| 935 | Top 15 Tricks for INSTANTLY Better Claude Designs | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 166 | 3,985 |
| 936 | It's happening... | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 143 | 4,619 |
| 937 | Good PC Deals Still Exist! | video | Gadgets and Technology | Gadgets and Technology | same | 249 | 5,268 |
| 938 | Best Starships for the Apocalpyse | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 148 | 3,969 |
| 939 | Elon's AI Agent Has a Massive Cost Problem | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 142 | 3,979 |
| 940 | What is the Future of IDEs | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 192 | 3,962 |
| 941 | Caves of Chaos and Keep in the Heroes of the Borderlands 5.5 Starter Set! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 178 | 3,988 |
| 942 | #266. D&D Beyond's WORST Feature Fixed? | podcast_episode | Tabletop RPG | Tabletop RPG | same | 128 | 4,306 |
| 943 | A Landslide Victory for Democrats | podcast_episode | News | News | same | 184 | 5,342 |
| 944 | Don't Approve the AI Model. Approve the App - Doneyli De Jesus, Langfuse | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 306 | 5,213 |
| 945 | OpenAI's NEW GPT-ADA! GPT-6.2 Astra is Fable 5.5 Level?! Hy4 IS OUT, DeepSeek V5, & More!  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 121 | 5,385 |
| 946 | Why Datasite Stopped Building Its Own Parsing - Adit Abraham, Reducto & Raj Bakhru, Datasi | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 144 | 5,345 |
| 947 | Building the AI Agent Is Easy. Proving It's Safe Isn't - Jonathan Osborne, NatWest | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 160 | 5,325 |
| 948 | Anthropic’s business is insane | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 233 | 5,258 |
| 949 | By R.L. Stine | video | Humor | Humor | same | 134 | 5,360 |
| 950 | Why AI Makes You 100x Faster but Not Your Company - Mitchell Troyanovsky, Basis | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 167 | 5,366 |
| 951 | Nate Silver On What the Polls Say — And What His Gut’s Telling Him \| The Ezra Klein Show | video | News | News | same | 181 | 5,372 |
| 952 | Why Trump Is Losing Young Men | video | News | News | same | 142 | 5,399 |
| 953 | Fate of the Galaxy - The BEST NEW Star Wars Game Is FREE! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 118 | 5,416 |
| 954 | Claude 2.0 Is Here. EVERYTHING in 15 Minutes | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 131 | 5,376 |
| 955 | Without Caching, Your AI Agent Costs 10x More - George Cameron, Artificial Analysis | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Agents & Harness Engineering | jev | 114 | 5,364 |
| 956 | North Korea stole $6.3 billion... and that’s not even the worst part | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 144 | 5,348 |
| 957 | Which MiniMax H3 model should you use? | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 135 | 5,363 |
| 958 | D&D: World of Warcraft Surprised Me | video | Tabletop RPG | Tabletop RPG | same | 212 | 5,306 |
| 959 | You don't need software anymore... | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 138 | 4,028 |
| 960 | MiniMax H3 in ComfyUI \| Character Swap, Talk, Sing & Timeline (Ep41) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 131 | 4,038 |
| 961 | The RPG companies that took on D&D in the 1990s | video | Tabletop RPG | Tabletop RPG | same | 175 | 3,937 |
| 962 | The First Apex Predator on Land | video | History | History | same | 148 | 3,955 |
| 963 | Mexico GP Driver Ratings | podcast_episode | Lifestyle | News | candidate | 129 | 4,037 |
| 964 | You've Never Lost $19 Billion. So Why Are You Playing It Safer Than Zuckerberg? | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 154 | 5,332 |
| 965 | NEW DeepSeek Harness - Super Agent! | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 147 | 5,381 |
| 966 | OLED iPad Mini is The Most Apple Product They've Ever Appled | video | Gadgets and Technology | Gadgets and Technology | same | 190 | 5,361 |
| 967 | The Ultimate Guide to Kling 4.0 | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 131 | 4,028 |
| 968 | A Guide to Election Night 2026 | podcast_episode | News | News | same | 236 | 3,920 |
| 969 | Make Your AI Agents Predictable With Graph Engineering - Zachary Blumenfeld, Neo4j | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 114 | 4,010 |
| 970 | Your AI Agents Shouldn't Care Where They Run - Nikhil Harithas, Factory | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | 300 | 3,968 |
| 971 | Better Search Took This AI Agent From 36% to 98% Accuracy - Aamir Shakir, Mixedbread | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 207 | 5,194 |
| 972 | Anthropic's RSI Breakthrough?! NEW Fable 5.5 Checkpoint, NEW GPT, DeepSeek Harness, & More | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 140 | 5,277 |
| 973 | Time for a Rebrand | video | News | AI and Software / AI News & Launches | candidate | 201 | 5,226 |
| 974 | You Can't Tell What's Real Anymore. Here's What Comes Next - Cristóbal Valenzuela, Runway | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 150 | 4,003 |
| 975 | Your Company Should Train Its Own AI Models - Will Brown, Prime Intellect | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 164 | 3,972 |
| 976 | Florida Learjet Crash - Second by Second 3D Replay with ATC audio \| God's Eye View | video | Visual Effects | News | candidate | 165 | 2,606 |
| 977 | My F-You To Sam Altman | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 164 | 2,616 |
| 978 | How our agent skills research, build, and test a complete Elastic integration | article | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | 149 | 3,805 |
| 979 | Debug a Slow Node.js App with OpenTelemetry, Elastic and AI | video | AI and Software / Software Engineering & DevOps | AI and Software / Evals & Observability | candidate | 158 | 2,606 |
| 980 | The Most Insane AI Film You'll See Today (Planet Hell) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 197 | 1,699 |
| 981 | Investigating Jared Kushner's Empire of Fraud & Corruption | video | News | News | same | 130 | 1,385 |
| 982 | Insane GitHub Repos To Actually 10x Claude Video Editing | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 207 | 1,760 |
| 983 | Normal-Looking Photos With Horrifying Backstories | video | History | History | same | 143 | 2,621 |
| 984 | Dory - NVIDIA's Looped Transformer | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 223 | 3,382 |
| 985 | A Political Rebellion in the Rio Grande Valley | podcast_episode | News | News | same | 162 | 4,002 |
| 986 | A Valid Key Let an AI Agent Delete Production - Sagar Batchu, Speakeasy | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 138 | 5,376 |
| 987 | AI Writes Code Faster Than Your Team Can Review It - Andrew Norrish, Sourcegraph | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 152 | 5,317 |
| 988 | HUGE CLAUDE MYTHOS 5.5 LEAK! Fable 5.5 INSANE, GPT-6.2 Astra, Gemini 4 Xenon & Carbon-H! A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 282 | 5,189 |
| 989 | Your AI Pilots Won't Move the P&L. Here's What Will - Adam Nahari, Apollo | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 132 | 5,334 |
| 990 | I Don't Fear AI Slop. I Fear Untold Stories - Zack Proser, WorkOS | video | AI and Software / Automation & No-Code AI | AI and Software / AI News & Launches | jev | 132 | 5,349 |
| 991 | Mexico GP Race Review | podcast_episode | News | News | same | 145 | 5,405 |
| 992 | The Alien Bounty Hunter of Star Citizen | video | Humor | Humor | same | 131 | 5,404 |
| 993 | I Made a Fruit Fly Review My Code - Nick Nisi, WorkOS | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 174 | 5,353 |
| 994 | Answer the Call - Talking Gifting Changes...Does this Kill the Grey Market? | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 148 | 3,986 |
| 995 | These 5 Words Cost 12% of Your Claude Code Usage | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 198 | 3,949 |
| 996 | We did VFX for Curry Barker's New Horror Short! (Mama Bear) | video | Visual Effects | Visual Effects | same | 165 | 4,157 |
| 997 | Salesforce Just Helped Microsoft. You're Picking The Winner Of A Trillion-Dollar Fight. | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 170 | 5,364 |
| 998 | GTA 6 on PC May be Coming Sooner than We Thought | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 152 | 5,404 |
| 999 | The World's First Fitness Resort ($40M) | video | Lifestyle | Lifestyle | same | 131 | 5,414 |
| 1000 | Want to Enjoy Music More? Go For a Run. | podcast_episode | Lifestyle | Lifestyle | same | 196 | 5,348 |

</details>
