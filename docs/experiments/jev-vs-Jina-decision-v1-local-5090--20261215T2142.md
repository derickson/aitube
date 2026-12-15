# Categorizer experiment: Jev vs Jina decision v1 (local 5090)

Run `jev-vs-Jina-decision-v1-local-5090--20261215T2142`, started 2026-12-15 21:42 UTC. Offline only: AI Tube's ingest path still categorizes with Jev.

## Setup

| | |
|---|---|
| Items | 1000 items from the earlier run `jev-vs-Jina-decision-v1-local-5090-before-fix--20261215T2043`, so both runs cover identical items |
| Jev | `~typesafe/jev-latest` via OpenRouter decisions API, re-run live through production `classify_content` |
| Candidate | `jina-decision-v1-nvfp4` via decisions API at a local RTX 5090 (`/v1/decisions`) |
| Judge | Hermes `profile default`, profile `aitube`, blind, A/B order randomized per item |
| Judged | only items where the two labelings differ |
| Concurrency | 4 items in flight (latencies are under that load) |
| Taxonomy | 10 categories, 16 topics |

## Headline

- **Both models answered** on 1000 of 1000 items (Jev failed 0, Jina decision v1 (local 5090) failed 0).
- **Same category:** 913 / 1000 (91.3%). **Same category and topic:** 830 (83.0%).
- **Judge on the 170 disagreements it ruled on:** Jina decision v1 (local 5090) better 60 (35.3%), Jev better 108 (63.5%), tie 2 (1.2%).
  - Different category: Jina decision v1 (local 5090) 24, Jev 61, tie 2 (of 87).
  - Same category, different topic: Jina decision v1 (local 5090) 36, Jev 47, tie 0 (of 83).
- **Jina decision v1 (local 5090) at least as good as Jev** (identical, judged better, or tie): 892 / 1000 (89.2%).
- **Judged acceptable** on disputed items (170): Jev 84.7%, Jina decision v1 (local 5090) 68.8%.

## Latency (ms)

| | n | mean | p50 | p90 | p99 | max |
|---|---|---|---|---|---|---|
| Jev | 1000 | 164 | 154 | 210 | 333 | 980 |
| Jina decision v1 (local 5090) | 1000 | 264 | 213 | 410 | 600 | 705 |
| Hermes judge | 170 | 6,879 | 6,453 | 9,171 | 15,369 | 15,593 |

Per item, Jina decision v1 (local 5090) minus Jev: median +62 ms; Jina decision v1 (local 5090) was faster on 92 of 1000 items (9.2%).

## By Jev's category

| Jev category | items | same category | same cat + topic | Jina decision v1 (local 5090) better | Jev better | tie |
|---|---|---|---|---|---|---|
| Tabletop RPG | 60 | 100.0% | 100.0% | 0 | 0 | 0 |
| AI and Software | 571 | 96.8% | 82.3% | 36 | 65 | 0 |
| Gadgets and Technology | 60 | 96.7% | 96.7% | 0 | 2 | 0 |
| News | 93 | 78.5% | 78.5% | 9 | 11 | 0 |
| Humor | 19 | 78.9% | 78.9% | 0 | 3 | 1 |
| Science Fiction and Fantasy | 82 | 80.5% | 80.5% | 1 | 14 | 1 |
| Film and Video | 16 | 87.5% | 87.5% | 1 | 1 | 0 |
| Lifestyle | 54 | 61.1% | 61.1% | 11 | 10 | 0 |
| Visual Effects | 19 | 84.2% | 84.2% | 2 | 1 | 0 |
| History | 26 | 96.2% | 96.2% | 0 | 1 | 0 |

## Confusion matrix

Rows: Jev's category. Columns: Jina decision v1 (local 5090)'s category.

| Jev \ cand | TR | AAS | GAT | N | Hum | SFAF | FAV | L | VE | His |
|---|---|---|---|---|---|---|---|---|---|---|
| Tabletop RPG | **60** | · | · | · | · | · | · | · | · | · |
| AI and Software | · | **553** | 14 | 1 | · | · | 3 | · | · | · |
| Gadgets and Technology | · | · | **58** | · | · | · | · | 2 | · | · |
| News | · | 11 | 3 | **73** | · | · | 4 | 1 | · | 1 |
| Humor | · | 1 | · | 1 | **15** | · | 1 | 1 | · | · |
| Science Fiction and Fantasy | 7 | · | 2 | 2 | · | **66** | 3 | · | 1 | 1 |
| Film and Video | · | 2 | · | · | · | · | **14** | · | · | · |
| Lifestyle | 1 | 1 | 3 | 10 | · | · | 5 | **33** | · | 1 |
| Visual Effects | · | 2 | · | 1 | · | · | · | · | **16** | · |
| History | · | · | · | · | · | · | 1 | · | · | **25** |

TR = Tabletop RPG, AAS = AI and Software, GAT = Gadgets and Technology, N = News, Hum = Humor, SFAF = Science Fiction and Fantasy, FAV = Film and Video, L = Lifestyle, VE = Visual Effects, His = History

## Topics

Where both picked a category that has topics (553 items), they chose the same topic 470 times (85.0%).

Most common topic disagreements:

| Jev topic | Jina decision v1 (local 5090) topic | items |
|---|---|---|
| Coding Agents & Software Factories | Agents & Harness Engineering | 11 |
| Search, RAG & Vector DBs | Software Engineering & DevOps | 8 |
| Coding Agents & Software Factories | AI News & Launches | 6 |
| AI News & Launches | Models, Training & Research | 6 |
| Software Engineering & DevOps | Coding Agents & Software Factories | 4 |
| Memory & Context Engineering | Agents & Harness Engineering | 4 |
| Generative Media | AI News & Launches | 3 |
| Evals & Observability | Security & AI Safety | 3 |
| Coding Agents & Software Factories | Models, Training & Research | 3 |
| AI News & Launches | Security & AI Safety | 2 |
| Security & AI Safety | AI News & Launches | 2 |
| Models, Training & Research | Agents & Harness Engineering | 2 |
| Evals & Observability | Agents & Harness Engineering | 2 |
| Automation & No-Code AI | Coding Agents & Software Factories | 1 |
| Automation & No-Code AI | Agents & Harness Engineering | 1 |

## Jina decision v1 (local 5090) confidence

Its probability for the category it chose. If wins against Jev concentrate in the high buckets, the confidence could be used to choose between the two models per item.

| Confidence | items | same category as Jev | Jina decision v1 (local 5090) better | Jev better | tie |
|---|---|---|---|---|---|
| 0.95–1.00 | 634 | 99.8% | 34 | 40 | 0 |
| 0.80–0.95 | 142 | 92.3% | 4 | 16 | 0 |
| 0.50–0.80 | 156 | 73.1% | 11 | 31 | 1 |
| 0.00–0.50 | 68 | 51.5% | 11 | 21 | 1 |

## Jev stability

Jev's live answer matched the category already stored on the item 993 / 1000 times (99.3%). Differences come from Jev not being fully deterministic or from taxonomy edits since the item was first categorized.

## Disagreements

| # | Title | Jev | Jina decision v1 (local 5090) | Verdict | Judge's rationale |
|---|---|---|---|---|---|
| 1 | Fyre and Doomsday | History | Film and Video | jev | The content explores and analyzes the Fyre Festival scandal as a past event, fitting History. It is not about movies, television, filmmaking, or video production, so Film and Video is not reasonable. |
| 2 | Set up an Amazon S3 dataset in Kibana, with no JSON and no Dev Tools | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | The tutorial is centered on Elasticsearch/Kibana querying and data federation, making the taxonomy’s Elasticsearch-specific Search, RAG & Vector DBs topic the stronger match. Software Engineering & DevOps is reasonable but less specific. |
| 3 | Every Tudor Black Bay in One Room - A Guide to the Current Collection | Gadgets and Technology | Lifestyle | jev | The content is a detailed comparison and buying guide for a collection of physical watches, making Gadgets and Technology the best fit. Lifestyle is too broad given the taxonomy's specific consumer-hardware category. |
| 4 | What's With All The Outages? | AI and Software / AI News & Launches | News | jev | The episode primarily covers software-platform outages, AI product performance, Windows updates, and AI security issues, making AI and Software the more specific category. Although the topic is somewhat broad for the mixed tech-news roundup, AI News & Launches is reasonable; generic News is too nonspecific. |
| 5 | OpenAI Just Dropped GPT-6.3 Astra Persistent Mode (What Each Level Unlocks) | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | The video is primarily a hands-on comparison of an AI coding agent building software at different effort levels, so Coding Agents & Software Factories is more specific. AI News & Launches is still reasonable given the new-feature framing. |
| 6 | I Cancelled Every Cloud Subscription | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | The content is primarily about installing and using HexOS, a NAS operating system, including self-hosted apps, VMs, data migration, and remote access. That fits non-AI software, server administration, and DevOps more directly than consumer hardware or gadget coverage. |
| 7 | IN subqueries break out of the WHERE clause in ES\|QL | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | The content is about ES\|QL query-language features and general Elasticsearch data analysis, not retrieval-augmented generation, semantic search, embeddings, or vector databases. Software Engineering & DevOps is therefore the appropriate topic. |
| 8 | SaaS is officially dead...1 prompt to make your own app stack | AI and Software / Automation & No-Code AI | AI and Software / Coding Agents & Software Factories | candidate | The content centers on AI-assisted vibe coding to build custom production applications, making Coding Agents & Software Factories the closer topic. Automation & No-Code AI is reasonable but less precise because this is app development rather than primarily workflow automation. |
| 9 | How a Tiny Chip Became America’s Biggest Weapon | News | AI and Software / AI News & Launches | candidate | The report centers on NVIDIA’s role in the AI industry and U.S.–China access to AI chips, making AI and Software with AI News & Launches more specific. News is also reasonable because export policy and geopolitics are central. |
| 10 | Dawn of War 4 Guide: Adeptus Mechanicus - Beginner Build Order & Basics | Science Fiction and Fantasy | Tabletop RPG | jev | The content is a strategy guide for a science-fiction RTS video game, so Science Fiction and Fantasy is the closer available category. It is not about a tabletop role-playing game or tabletop hobby activity. |
| 11 | How FAST Can You Go Until You DIE? | Science Fiction and Fantasy | Visual Effects | tie | The content is a science-style exploration of human physiological limits at extreme speeds, not science-fiction/fantasy media or a discussion of visual-effects production. Any VFX present merely illustrates the subject. |
| 12 | You Can't Vibe Code Your Business Rules Into Lean | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The content focuses on formal verification, software specifications, and defining business rules rather than AI coding agents or software factories. Software Engineering & DevOps is the closer topic. |
| 13 | Keep the Harness, Own Your Inference — Francisco Javier Arceo, Baseten | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | The content centers on agent-loop infrastructure and harness engineering—server-side state, tool execution, retrieval, compaction, and scalable agent serving—rather than primarily on AI writing software. Coding harnesses and a coding-fix demo make A reasonable, but B is more precise. |
| 14 | Squadron 42 Skipped The Game Awards \| It Probably Shouldn't Have | Science Fiction and Fantasy | News | jev | The content is commentary about Squadron 42, a science-fiction video game, so Science Fiction and Fantasy is the closest category. Its discussion of a recent awards-show absence does not make general News the better fit. |
| 15 | Don't fly a Reclaimer solo until you watch this! Star Citizen | Science Fiction and Fantasy | Tabletop RPG | jev | The content is a gameplay guide for the science-fiction video game Star Citizen, making Science Fiction and Fantasy the closer category. It has no connection to tabletop role-playing games. |
| 16 | Introducing Point to Point \| Rivian | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content centers on Rivian's autonomous-driving system, which fits Robotics & Physical AI more specifically than the broader consumer-hardware category. Gadgets and Technology remains reasonable because the feature is demonstrated as part of a physical consumer vehicle. |
| 17 | wtf is Unhobbling & why your agent harness is holding Claude back | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | The content is specifically about auditing and simplifying agent harness rules and architectures, making Agents & Harness Engineering the strongest fit. Coding Agents & Software Factories is still reasonable because the audit is built into Claude Code and applied to coding-agent workflows, but that is secondary to harness design. |
| 18 | The Chips at the Center of Everything | News | Gadgets and Technology | jev | The episode primarily frames semiconductor technology through current US-China geopolitical tensions, national security, and Taiwan, making News the better fit. Gadgets and Technology is defined around consumer hardware and product coverage, not semiconductor geopolitics and supply chains. |
| 19 | Master 97% of Claude Duet in Under 23 Minutes | AI and Software / Automation & No-Code AI | AI and Software / Agents & Harness Engineering | jev | The content is a practical setup and workflow guide for a personal AI assistant, fitting Automation & No-Code AI. It discusses using and configuring an existing agent rather than building agent architectures or harnesses. |
| 20 | Reacting to our 2026 F1 Championship table predictions | Lifestyle | News | candidate | The content is sports analysis about Formula 1 championship results, which fits current-events reporting/commentary under News better than the personal-life and general-vlogging scope of Lifestyle. |
| 21 | Nice One, Microsoft | News | AI and Software / AI News & Launches | candidate | The roundup is centered on software and AI-industry news, led by Microsoft’s AI warning and Anthropic’s safeguards, making AI and Software with AI News & Launches the more specific fit. News is broad but still reasonable given the multiple current-events stories. |
| 22 | Members Only Videos are a HUGE Problem on YouTube | Film and Video | AI and Software / AI News & Launches | jev | The content is commentary about YouTube’s video platform and its handling of members-only videos, fitting Film and Video. It is not about AI or an AI-related launch. |
| 23 | Claude just claimed 8 more unsolved Math problems... | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | jev | The content reports and comments on claimed Claude-assisted mathematical breakthroughs rather than explaining model architecture, training, or technical AI research. AI News & Launches is the better fit. |
| 24 | I Tested Rivian’s New Self-Driving...Did They Finally Do It? | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content primarily evaluates Rivian’s autonomous-driving AI, which explicitly fits Robotics & Physical AI through the taxonomy’s inclusion of autonomous vehicles. The vehicle is a physical consumer product, but the focus is its self-driving software rather than general automotive hardware. |
| 25 | I Tried Rivian's Point to Point Autonomy: Here's What Happened | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content specifically evaluates an autonomous-driving system in real-world conditions, which fits Robotics & Physical AI more precisely than the broader consumer-hardware category. Gadgets and Technology remains reasonable because the system is tested as a feature of a consumer vehicle. |
| 26 | Rivian Gave me Access to Their Self Driving - It’s Impressive | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content centers on Rivian's autonomous-driving system, which the taxonomy explicitly places under AI and Software's Robotics & Physical AI topic. Gadgets and Technology is reasonable because it is a hands-on car technology demo, but it is less specific and excludes products primarily about AI. |
| 27 | My First Rivian Point To Point Ride! Incredible Progress Shown On The Hardest Route I Coul | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content primarily evaluates Rivian’s AI-powered autonomous-driving software and embodied driving system, which fits Robotics & Physical AI more specifically than general consumer hardware. |
| 28 | AFK Engineering (Part 2): Gemini Managed Agents — Philipp Schmid, Google DeepMind | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The demonstrated system is specifically an AI GitHub pull-request reviewer, which falls directly under coding agents and AI code review. Harness architecture, sandboxing, tools, and credentials make B reasonable, but they support a coding-focused agent. |
| 29 | AI ruined google docs. I removed it. | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | The content centers on using Claude to write CSS and JavaScript for a browser extension, making Coding Agents & Software Factories the better fit. It criticizes Gemini’s integration, but it is not primarily news or launch reporting. |
| 30 | Music Assistant is WAY More Powerful Than I Thought! | AI and Software / Automation & No-Code AI | Gadgets and Technology | jev | The content primarily covers an open-source smart-home software platform and its automations, not consumer hardware. B has the correct category, though its Automation & No-Code AI topic is only a partial fit because AI is a secondary feature. |
| 31 | Abu Dhabi GP Driver Ratings | Lifestyle | News | candidate | The content analyzes a recent Formula 1 race and driver performances, making News the closest available category. Lifestyle does not reasonably describe sports commentary. |
| 32 | Google's New Way Of Designing With AI Is Actually Insane | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The content focuses on Claude using AI skills and tools to write, improve, and test website code, making Coding Agents & Software Factories the more specific fit. Agents & Harness Engineering is still reasonable because agent skills, MCP tooling, and autonomous verification are central mechanisms. |
| 33 | I Tested IBM’s Free Docling V2 Models on 110 Pages | AI and Software / Models, Training & Research | AI and Software / Search, RAG & Vector DBs | candidate | The content centers on document parsing and extraction for RAG pipelines, which is explicitly covered by Search, RAG & Vector DBs. Models, Training & Research is also reasonable because it benchmarks specific models and discusses their architecture, but it is less precise. |
| 34 | Episode 46 \| Jenny White \| Strategic Account Director at Televerde | Lifestyle | AI and Software / AI Strategy & Forward-Deployed | jev | The episode primarily profiles Jenny White’s personal career, incarceration, rehabilitation, mentorship, and Televerde’s employment model. AI’s limitations in sales are a secondary discussion, not the central focus, so AI Strategy & Forward-Deployed overstates the AI angle. |
| 35 | They’re finally doing it | News | AI and Software / AI News & Launches | jev | This is a general tech-news roundup covering AI music policies alongside hardware privacy, security, and market stories, so News best captures the overall content. AI and Software is reasonable because the lead story concerns AI-generated music, but AI News & Launches is too narrow for the full roundup. |
| 36 | One Planet Cost Me 12 Ships \| Total War in Space Meets Empire at War \| Blackwatch Command  | Science Fiction and Fantasy | Tabletop RPG | jev | The content concerns an in-development science-fiction space strategy video game, making Science Fiction and Fantasy the closest available category. It is not a tabletop role-playing game or RPG-adjacent tabletop hobby content. |
| 37 | Doug DeMuro Thinks The Rivian R2 is the Best EV Ever? | Lifestyle | News | candidate | The content reports and comments on a forthcoming EV, its market prospects, and competitive position, making News more fitting than the catch-all Lifestyle category. |
| 38 | 10 Incredible New RTS Mods You Need to Try! | Lifestyle | Tabletop RPG | jev | The content is about video-game mods for real-time strategy games, not tabletop role-playing games. With no dedicated video-game category, Lifestyle is the taxonomy’s reasonable default. |
| 39 | How Elasticsearch ES\|QL queries files on S3 without indexing | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | B is the stronger taxonomy match because Search, RAG & Vector DBs explicitly includes Elasticsearch. A remains reasonable because the content is a technical database/query-engine deep dive rather than AI-focused search or RAG. |
| 40 | Pomelli can now turn your photos and video clips into short promo videos. | AI and Software / Generative Media | AI and Software / AI News & Launches | candidate | The content primarily reports the launch and features of a Google Labs AI product rather than deeply examining its generative-video technology, so AI News & Launches is the better fit. Generative Media remains reasonable because video generation is the product’s core function. |
| 41 | The Darién Gap: The Deadliest Jungle On Earth | News | History | jev | The content primarily explains the Darién Gap as a present-day geopolitical and migration crisis, making general world-affairs reporting the better fit. Historical episodes such as the Darién Scheme provide background rather than define the main subject. |
| 42 | Star Citizen Still Sabotages Its Own Most Amazing Moments (Ft. For Science) | Science Fiction and Fantasy | Tabletop RPG | jev | The content analyzes Star Citizen, a science-fiction video game, and its sandbox design. It is not about tabletop role-playing games or tabletop hobby content. |
| 43 | Tesla Owner Drives the 2027 BMW X5 - This Ruined Me | Lifestyle | Gadgets and Technology | candidate | The content is primarily a detailed review of a physical consumer technology product—a 2027 BMW X5—including its features, performance, efficiency, and driver-assistance hardware. Lifestyle is less appropriate because the vehicle review, not the reviewer’s personal life, is the central subject. |
| 44 | The 100-Year Plan to Transform Scotland | News | Lifestyle | candidate | This is an environmental documentary about ecological restoration, not current-events reporting. With no environment or nature category available, Lifestyle is the taxonomy’s default fallback. |
| 45 | Inference Engineering for Coding Agents — Philip Kiely, Baseten | AI and Software / Inference & GPU Infrastructure | AI and Software / Coding Agents & Software Factories | jev | The content uses coding agents as the workload, but its main subject is inference-system optimization through model routing, caching, profiling, kernels, latency, and cost. Coding Agents is reasonable contextually, while Inference & GPU Infrastructure is the more precise topic. |
| 46 | The End of the Cybertruck, a Culture War on Wheels | News | Gadgets and Technology | jev | The piece is primarily current-event reporting and cultural analysis of the Cybertruck’s discontinuation, making News the stronger category. Gadgets and Technology is still reasonable because it substantially discusses the vehicle’s cost, range, manufacturing, and practical shortcomings. |
| 47 | Dario is at it again... | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | candidate | The content centers on AI safety, governance, recursive self-improvement risks, and proposed regulation, making Security & AI Safety the more specific fit. AI News & Launches is still reasonable because it comments on a CEO essay, company actions, and industry reactions, but those developments serve the safety-policy discussion. |
| 48 | Reaction to Abu Dhabi GP qualifying | News | Film and Video | jev | The content reports and analyzes a current Formula 1 qualifying event, making News the closest available category. It is not about movies, television, filmmaking, or video production. |
| 49 | Under 40 Hours! Porsche Taycan Cannonball Run - Pushing For The NY To LA Electric Record | Gadgets and Technology | Lifestyle | jev | The content centers on an electric vehicle's charging, battery management, efficiency, and record-setting performance, making consumer hardware/technology the best fit. Although presented as a road trip, Lifestyle misses the video's primary technical automotive focus. |
| 50 | Judgement Is the Last Job — Ishaan Dey, Google DeepMind | AI and Software / Agents & Harness Engineering | AI and Software / AI Strategy & Forward-Deployed | candidate | The content primarily presents AI product strategy and design lessons from shipping an agent platform, making A the stronger fit. B is still reasonable because agent swarms, plugins, interfaces, and platform foundations are substantive examples. |
| 51 | I Just Bought 10,000 Shares of Rivian. Here’s Why I’m Not THAT Crazy | Lifestyle | News | jev | The content is a personal investment thesis and documentation project, not current-events reporting. With no finance or business category, Lifestyle is the taxonomy’s default fit. |
| 52 | I hacked Alexa!!! NO MORE ADs | AI and Software / Automation & No-Code AI | Gadgets and Technology | jev | The content primarily explains a software-based Home Assistant automation and custom Alexa skill, making A the closer fit despite its AI-oriented topic being imperfect. B is still reasonable because the project centers on modifying the user experience of an Echo Show. |
| 53 | Jesse Eisenberg Is Trying to Be Good, but Fame Keeps Getting in the Way | Lifestyle | Film and Video | jev | The content is primarily a personal interview about Eisenberg’s identity, anxiety, guilt, fame, and life experiences, making Lifestyle the better fit. Film and Video is still reasonable because his acting career and new film frame much of the discussion, but film analysis or filmmaking is not the main subject. |
| 54 | Uh... Is Encryption Broken Now? | News | AI and Software / Security & AI Safety | candidate | The content centers on encryption security, post-quantum cryptography, alleged AI attacks on RSA, and related security research. Although presented as tech news, the taxonomy’s specific Software & AI Security topic is a better fit than general News. |
| 55 | Purging The Witch Wood of Godless Horrors \| BODYCAM | Science Fiction and Fantasy | Film and Video | jev | The content centers on gameplay in a supernatural horror/fantasy setting involving a witch’s curse and monsters. Film and Video is not appropriate merely because the gameplay is presented as a video. |
| 56 | I tried Amazon's new open-weight model... can it beat China? | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | jev | The content is primarily commentary on Amazon’s model launch, positioning, benchmarks, and business strategy rather than a technical deep dive into model research or training. Models, Training & Research remains reasonable because it includes capability and benchmark analysis of specific models. |
| 57 | Portal 2's Source Code Leaked (and it's hilarious) | Humor | AI and Software / Software Engineering & DevOps | jev | The source code is the subject matter, but the video's primary purpose is comedic entertainment built around funny developer comments, making Humor the better fit. Software Engineering & DevOps remains a reasonable secondary interpretation because it discusses real code, technical debt, and developer culture. |
| 58 | These FREE AI Tools are INSANE \| FREE & LOCAL #1 | AI and Software / Generative Media | AI and Software / AI News & Launches | candidate | The content is explicitly an AI news show and roundup of several newly available local tools, making AI News & Launches the stronger fit. Generative Media is still reasonable because nearly every featured tool supports creative media generation or editing. |
| 59 | Try Pillowfort, an experimental game creation tool built with game creators | AI and Software / Software Engineering & DevOps | AI and Software / AI News & Launches | candidate | The content is a brief announcement of a new experimental Google Labs product, making AI News & Launches the better fit. It does not meaningfully discuss programming, engineering practices, or DevOps. |
| 60 | I Built a Fully Local JARVIS That Runs My Software Factory (Here's How) | AI and Software / Voice AI | AI and Software / Coding Agents & Software Factories | jev | The main subject is a fully local voice assistant and its speech-to-text, turn-taking, reasoning, and text-to-speech pipeline; the software factory is a major application it controls, making A reasonable but secondary. |
| 61 | Build a Coding Agent Harness From an Empty Loop — Tejas Kumar, IBM | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The content focuses specifically on building a coding agent, so the taxonomy’s more specific Coding Agents & Software Factories topic takes precedence. Agents & Harness Engineering remains reasonable because harness architecture, tools, permissions, and task orchestration are central. |
| 62 | The App Era Is Ending. Even Salesforce Says You Might Never Need To Log In Again. | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI News & Launches | candidate | The content primarily reports and comments on a Salesforce–OpenAI product launch and its implications, making AI News & Launches the stronger fit. AI Strategy & Forward-Deployed is still reasonable because it discusses enterprise workflows and adoption. |
| 63 | M-M-Max Headroom Showed Us The Future | Science Fiction and Fantasy | Film and Video | jev | The content analyzes Max Headroom, a specifically science-fiction television character and franchise, including its futuristic media and AI themes. Film and Video is the fallback for screen-media commentary that is not specifically science fiction or fantasy. |
| 64 | From 52k to 112k log lines/s: 3 settings and logsdb_columnar in Elasticsearch | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | A is the stronger match because the content centers on Elasticsearch indexing, storage layout, ingestion, and query trade-offs, and Elasticsearch is explicitly included under Search, RAG & Vector DBs. B remains reasonable because the benchmark also concerns logging infrastructure and operational performance. |
| 65 | The Anthropic Situation | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | candidate | The content primarily reports and comments on a current controversy involving Anthropic and Claude, making AI News & Launches the better fit. Models, Training & Research is still reasonable because the discussion examines model behavior and claimed research failures. |
| 66 | Your Automation Is Overthinking It — Chibi Vikram & Kevin Bernstein, UiPath | AI and Software / Agents & Harness Engineering | AI and Software / Automation & No-Code AI | jev | The content primarily examines agent architecture and orchestration—routing tasks among deterministic workflows, fast models, and deeper reasoning agents. UiPath makes Automation & No-Code AI reasonable, but the technical focus is more specifically on agent orchestration. |
| 67 | Nemotron-Labs-Image-30B-A3B - Autoregressive Images | AI and Software / Models, Training & Research | AI and Software / Generative Media | jev | The content is primarily a technical examination of a specific model’s architecture, tokenization method, mathematical codebook, and capabilities, which fits Models, Training & Research best. Generative Media is still reasonable because the model generates images and its output is demonstrated. |
| 68 | I didn't expect this from Amazon | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | The content centers on Ergo’s capabilities, benchmark position, pricing, and practical performance against other models, fitting capability and benchmark analysis of a specific model. AI News & Launches is also reasonable because it covers a new Amazon model release, but it is less precise than Models, Training & Research. |
| 69 | Our 2026 Abu Dhabi GP predictions | Lifestyle | Film and Video | jev | The content is about Formula 1 race predictions, not movies, television, filmmaking, or video production. With no sports category available, Lifestyle is the taxonomy’s reasonable default. |
| 70 | Laravel Rust Has Landed And It's Fast (Explained in 5 minutes) | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The content is primarily a technical overview of a Rust-based Laravel framework, emphasizing type safety, async concurrency, and server performance, so Software Engineering & DevOps is the stronger topic. Coding agents are a substantial secondary theme, making A reasonable but less precise. |
| 71 | Anthropic just cracked Internet Encryption | AI and Software / Security & AI Safety | AI and Software / AI News & Launches | jev | The content centers on a rumored cryptographic breakthrough and its potential to compromise internet encryption, making Security & AI Safety the more specific fit. AI News & Launches is still reasonable because the video primarily reports and speculates on an unconfirmed Anthropic development. |
| 72 | Qatar GP Driver Ratings | Lifestyle | News | candidate | The content analyzes performances in a recent Formula 1 event, making News the closest available category for current-event sports commentary. Lifestyle does not reasonably describe the subject. |
| 73 | Is it finally over? | News | Gadgets and Technology | candidate | The roundup is mainly about hardware and technology industry developments, especially RAM, NAND, GPUs, and chips, making Gadgets and Technology more specific. News is still reasonable because the format centers on reporting current events. |
| 74 | The biggest launch in gaming history has one major flaw... | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The content primarily covers reverse engineering, static recompilation, shader translation, and porting console software to Windows. Claude's coding assistance is a secondary detail, so Software Engineering & DevOps fits better than Coding Agents & Software Factories. |
| 75 | 430 - Exploring the World of Warcraft (Preview) | Science Fiction and Fantasy | Tabletop RPG | jev | The episode is primarily a historical and worldbuilding discussion of the Warcraft fantasy-media franchise, making Science Fiction and Fantasy the stronger fit. Tabletop RPG remains reasonable because the hosts explicitly examine what gamemasters can borrow from Warcraft. |
| 76 | The Claude sabotage drama is getting weird | AI and Software / Evals & Observability | AI and Software / Security & AI Safety | jev | The content primarily examines controlled evaluations, benchmark results, reruns, and methodological explanations for Claude's alleged sandbagging, making Evals & Observability the stronger fit. Security & AI Safety is still reasonable because deceptive underperformance and alignment concerns motivate the investigation. |
| 77 | I am One Failure Away From Data Loss | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | The content centers on configuring HexOS/TrueNAS and its peer-to-peer backup feature, making Software Engineering & DevOps the stronger fit. The NAS hardware focus still makes Gadgets and Technology a reasonable secondary labeling. |
| 78 | SaltEMike Reacts to The Community's Reaction to Player Trading Hubs...It's BAD... | Science Fiction and Fantasy | Tabletop RPG | jev | The content discusses the economy of Star Citizen, a science-fiction video game, making Science Fiction and Fantasy the closest available category. It is not about tabletop role-playing games or their adjacent hobby content. |
| 79 | 94% Fewer Tokens? I Tested Gortex With Claude Code | AI and Software / Search, RAG & Vector DBs | AI and Software / Coding Agents & Software Factories | candidate | The content primarily tests a code-understanding tool within Claude Code to improve an AI coding agent’s workflow and token efficiency, making Coding Agents & Software Factories the stronger topic. Search, RAG & Vector DBs is reasonable because Gortex retrieves relevant code context through a knowledge graph, but retrieval is supporting the coding-agent use case. |
| 80 | Pedro Pascal’s Life Began With a Rupture. He’s Still Coming to Terms With It. | Lifestyle | Film and Video | jev | The interview is primarily a personal-life profile centered on Pascal’s family trauma, immigration, identity, and healing, making Lifestyle the better fit. His acting career and film provide context rather than the main subject. |
| 81 | you need to try Nod RIGHT NOW!! (n8n's open-source AI agent) | AI and Software / Security & AI Safety | AI and Software / Agents & Harness Engineering | jev | The content centers on Nod’s security architecture, credential isolation, checker agents, and resistance to malicious instructions, making Security & AI Safety the more specific fit. Agents & Harness Engineering is still reasonable because it discusses the agent’s architecture and deployment. |
| 82 | Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Inference & GPU Infrastructure | candidate | The content centers on replacing general-purpose LLM inference with a specialized model to reduce latency, cost, and invalid outputs, which fits Inference & GPU Infrastructure more directly. It is also a reasonable enterprise AI product case study, so B is acceptable but less precise. |
| 83 | How to Make Pro-Level AI Animation (Complete Guide) | Visual Effects | AI and Software / Generative Media | candidate | The content focuses on an AI-driven animation workflow using generative video tools, reusable assets, and reference images, which directly fits AI and Software / Generative Media. Although animation overlaps with Visual Effects, the primary subject is AI media generation rather than VFX craft. |
| 84 | The wild world of tech in 2027... | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | candidate | This is primarily a broad trend roundup and prediction piece about the software and AI industry, making AI News & Launches the stronger fit. Coding agents and AI-generated software are major themes, so B remains reasonable but is too narrow for the full content. |
| 85 | From Wirecutter: Don’t let Inflated Prices Ruin your Black Friday | Lifestyle | Gadgets and Technology | jev | The content is general consumer-shopping advice about identifying genuine Black Friday savings, which fits Lifestyle as the default category. It is not specifically about consumer electronics or hardware, so Gadgets and Technology is too narrow. |
| 86 | This Might Be The Coolest Feature in Alpha 5.0 PTU (Currently Disabled) | Science Fiction and Fantasy | Gadgets and Technology | jev | The content is primarily about a new feature in the science-fiction game Star Citizen, with peripherals serving as the feature’s application rather than the main subject. It is not chiefly a hardware review, unboxing, or discussion of a physical consumer-tech product. |
| 87 | Don’t Let Go: My Balloon Training for the Macy’s Thanksgiving Day Parade | News | Film and Video | jev | This is reported current-events coverage of the Macy’s Thanksgiving Day Parade and its behind-the-scenes preparations. It is not primarily about film, television, filmmaking, or video production. |
| 88 | I’m Sorry for Making This - Game Mashups Explained | AI and Software / Generative Media | AI and Software / AI News & Launches | jev | The content examines AI-generated video-game mashups as a creative medium, making Generative Media the closer topic. It is not primarily reporting an AI launch, announcement, or industry news. |
| 89 | Our 2026 Qatar GP predictions | Lifestyle | Film and Video | jev | The content is about Formula 1 race predictions, not movies, television, filmmaking, or video production. With no sports category available, Lifestyle is the taxonomy’s designated default and is therefore the more reasonable labeling. |
| 90 | No AI Slop Manifesto | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | The content focuses on AI-generated code, pull requests, developer skill, and AI’s effects on software-development workflows, which directly fits Coding Agents & Software Factories. It discusses a newly published manifesto, but it is not primarily AI industry news or a product launch. |
| 91 | Las Vegas GP Driver Ratings | Lifestyle | News | candidate | The content analyzes and rates drivers in a recent Formula 1 race, making News the closest available category for current-event sports commentary. Lifestyle is only a fallback and does not meaningfully describe the subject. |
| 92 | Independent filmmakers in India bring big-screen stories to life with Google Flow. | Film and Video | AI and Software / Generative Media | candidate | The content centers on filmmakers using Google Flow, an AI generation tool, to create films, which directly matches AI and Software's Generative Media topic. Film and Video is reasonable given the showcase of short films, but it is less specific to the AI-assisted creative workflow emphasized. |
| 93 | Anthropic JUST Solved Mathematics… Now what? | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | The content primarily analyzes Claude's purported mathematical reasoning capabilities and their implications, fitting capability analysis of a specific model under Models, Training & Research. AI News & Launches is reasonable but less precise because the focus is not mainly a product launch or industry roundup. |
| 94 | Jensen is back | News | AI and Software / AI News & Launches | candidate | The content is AI-industry news and commentary about Nvidia’s leadership, market value, and role in AI infrastructure, so the specialized AI News & Launches label is more precise. General News is reasonable but less specific. |
| 95 | Your Components Are Agent Tools Now (UI SDK) | AI and Software / MCP & Agent Interop | AI and Software / Agents & Harness Engineering | jev | The content centers on exposing UI components through structured APIs so agents can build and operate interfaces, which directly matches agent tool/API design, generative UI, and agents acting on the web. Agents & Harness Engineering is reasonable but less specific. |
| 96 | Mac Gaming is Solved But Not By Apple | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | The content primarily examines an open-source virtualization and compatibility tool for running PC games on macOS, making AI and Software the better category. Mac hardware performance is tested, but the central subject is software rather than a consumer-hardware review. |
| 97 | Harness Adapters - Fit Your Model to Your Harness | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | candidate | The content centers on LoRA fine-tuning, reinforcement-learning methodology, data selection, and capability evaluation for a specific model, making Models, Training & Research the stronger fit. Coding Agents & Software Factories is still reasonable because the adapters target coding-agent harnesses. |
| 98 | ES\|QL Data Federation: Elasticsearch now queries data where it lives | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | The content specifically concerns Elasticsearch, which is explicitly covered by Search, RAG & Vector DBs. Software Engineering & DevOps is reasonable but less specific. |
| 99 | How to query Amazon S3 from Elasticsearch with ES\|QL, no ingest required | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | The content is about Elasticsearch as a general database/query and cloud data-federation tool, fitting Software Engineering & DevOps. It does not concern search, RAG, embeddings, or vector retrieval, so B is not a reasonable topical match. |
| 100 | Kibana custom panels: Any dashboard visual, generated from one prompt | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | candidate | The content primarily announces and explains a new AI-powered Kibana feature rather than examining coding agents or AI-driven software development workflows. AI News & Launches is therefore the better fit. |
| 101 | I Rebuilt the Maduro Raid in God’s Eye View | Visual Effects | AI and Software / Generative Media | jev | The presentation centers on a 3D reconstruction of the raid, fitting visual effects and creative computer graphics. Nothing provided indicates that AI-generated media is the primary subject or method. |
| 102 | This Tiny Chip Trains Its Own Neural Network in 18 Seconds | AI and Software / Models, Training & Research | AI and Software / Robotics & Physical AI | jev | The content primarily explains neural-network training, optimization, accuracy, and resource constraints, making Models, Training & Research the stronger topic. Robotics & Physical AI is plausible because the training occurs on an embedded hardware device, but no robot or embodied system is central. |
| 103 | Anthropic Warned Us About AI. Then It Went Public. | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | candidate | The central subject is Anthropic’s AI-risk and safety stance, including governance, access restrictions, and conflicts with commercial incentives, so Security & AI Safety is the stronger topic. AI News & Launches is reasonable because the video is commentary tied to company developments, but those developments frame the safety critique rather than dominate it. |
| 104 | Herdr Finally Has a Desktop App (And It's Wildly Customizable) | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | Herdr is an agent-management harness, but the content specifically centers on managing coding agents such as Claude Code and Codex, making the more specific Coding Agents & Software Factories topic the better fit. |
| 105 | We Flew a Loaded Liberator to a Star Citizen Convention | Science Fiction and Fantasy | Gadgets and Technology | jev | The content is primarily about gameplay and ships in the science-fiction game Star Citizen. The VR headset promotion is only a sponsorship, so Gadgets and Technology does not describe the main content. |
| 106 | Alex talks Alt History with two of his favorite YouTubers: Ryan McBeth and the Feral Hist | Science Fiction and Fantasy | History | jev | The conversation primarily concerns alternate-history fiction as a genre, including authors’ writing processes, worldbuilding, and plausibility. Historical events provide source material, but the content is not chiefly an exploration of actual history. |
| 107 | Is Star Citizen Changing to a Subscription Model? Now?! | Science Fiction and Fantasy | News | candidate | The content reports and comments on a current monetization change in Star Citizen, making News the better fit. Its subject is a science-fiction game, but the discussion is about subscriptions and pay-to-win mechanics rather than science-fiction themes or media analysis. |
| 108 | Star Citizen Might be Going Pay to Win (I hope not) | Science Fiction and Fantasy | Tabletop RPG | jev | Star Citizen is science-fiction media, so A is the closer and reasonable fit despite the content focusing on a video game's monetization. It is not a tabletop role-playing game or tabletop hobby content. |
| 109 | OpenAI is Cooked | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | candidate | The video is primarily a hot take on current AI-model reputations and influencer-driven industry commentary, making AI News & Launches the better fit. Coding-agent use is a substantial example, so A remains reasonable. |
| 110 | I Played GTA VI at 60 FPS | AI and Software / Generative Media | Gadgets and Technology | jev | The content primarily demonstrates AI-based neural rendering, upscaling, and frame generation rather than reviewing consumer hardware. Generative Media is a reasonable topic for AI-generated and enhanced video frames. |
| 111 | Anthropic Ran 1,000 AI Agents For 8 Days. Yours Still Needs The Same Thing Explained Again | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | The content concerns long-running agents, so A is reasonable, but its central focus is structuring, centralizing, and updating the context and instructions agents rely on. That makes Memory & Context Engineering the more specific and accurate topic. |
| 112 | The only software that didn’t break this week... | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The content is primarily a technical overview of the Solid 2.0 web framework and its async-data design. Coding-agent support is a secondary feature, not the main subject. |
| 113 | The Gigantic Machine Deep Under Antarctica | News | Film and Video | jev | The content reports a current Nobel Prize and explains the scientific discovery behind it, making News the better available category. Film and Video concerns film, TV, criticism, or production—not merely content presented as a video. |
| 114 | What it takes to set intelligence free — Fabian Hedin, Lovable | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The content emphasizes runtime and harness architecture, making A reasonable, but those systems specifically enable long-running coding agents to generate and verify software, so the more specific Coding Agents & Software Factories topic fits better. |
| 115 | ‘Did A.I. Break the Internet?’ and Other Things We’ve Worried About This Week | AI and Software / Security & AI Safety | AI and Software / AI News & Launches | jev | The content centers on vulnerabilities, security patches, technical debt, and outages rather than AI product launches or general industry news. AI is relevant mainly because it accelerates vulnerability discovery, making Security & AI Safety the stronger topic. |
| 116 | Post-Training Gemini 4 for Real Engineering Work — Melvin Johnson, Google DeepMind | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | candidate | The talk primarily covers post-training Gemini 4 through reinforcement learning, task sourcing, reward design, and hardened evaluations, so Models, Training & Research is the stronger fit. Coding Agents & Software Factories is still reasonable because the model is trained and evaluated specifically for software-engineering work. |
| 117 | I Tested Astra 6.2 vs. Fable 5.2 on 12 Real Use Cases | AI and Software / Models, Training & Research | AI and Software / Evals & Observability | jev | This is primarily a capability and benchmark comparison of two specific models, which directly matches Models, Training & Research. Evals & Observability is also reasonable because the video systematically evaluates outputs, cost, and speed. |
| 118 | Prescale the search tier ahead of traffic with Minimum Search VCUs for Elasticsearch Serve | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | The content specifically concerns provisioning and scaling Elasticsearch search capacity, which fits Search, RAG & Vector DBs most directly. Software Engineering & DevOps is reasonable given the serverless capacity-management focus, but less specific. |
| 119 | Our 2026 Las Vegas GP predictions | Lifestyle | News | candidate | The episode discusses and predicts a current Formula 1 race, making News the closest available category for current-event sports commentary. Lifestyle is only a fallback and does not reasonably describe the content. |
| 120 | Google Just Released Something To Fix AI Agent's Biggest Problem | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The content focuses on improving Claude Code and coding-agent behavior within software projects, making Coding Agents & Software Factories the more specific fit. Agents & Harness Engineering is still reasonable because it discusses agent rules, skills, and reliability mechanisms. |
| 121 | Tesla “Hater” Uses Full Self-Driving for a Month | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content primarily evaluates Tesla's AI-driven autonomous-driving system, which fits Robotics & Physical AI more specifically than general consumer hardware. Gadgets and Technology remains a reasonable broader classification because it is framed as a hands-on Tesla feature review. |
| 122 | People Are Super Weird About The Moon (And Always Have Been) | Lifestyle | History | candidate | The content examines the long history of beliefs about lunar effects and contrasts them with modern evidence, making History the closer fit. Lifestyle is too generic and does not capture the historical focus. |
| 123 | I love you so jevving much — Diogo Almeida, TypeSafe AI | AI and Software / Models, Training & Research | AI and Software / Agents & Harness Engineering | candidate | The central subject is engineering reliable autonomous AI systems and machine-native agent infrastructure; RLHF and model behavior provide the motivation, making B reasonable but secondary. |
| 124 | The Ultraviolent, Wildly Successful, Uniquely American Phenomenon of Grand Theft Auto: 13  | News | Film and Video | jev | The content is current reporting and cultural analysis tied to the anticipated release of GTA VI, so News is the best available category. Film and Video explicitly concerns movies, TV, filmmaking, and video production, not video games. |
| 125 | Hack ANYTHING | AI and Software / Coding Agents & Software Factories | AI and Software / Security & AI Safety | jev | The content primarily shows ChatGPT generating and modifying code, patching Home Assistant integrations, and automating a developer workflow, making Coding Agents & Software Factories the stronger fit. Security & AI Safety is plausible because it involves AI-assisted reverse engineering and device hacking, but security is not the main focus. |
| 126 | What will Nvidia do now? | Humor | News | jev | The purported Nvidia scandal is presented as fabricated satire, making comedy the primary purpose rather than genuine current-events reporting. |
| 127 | Building strong safety evaluations | AI and Software / Evals & Observability | AI and Software / Security & AI Safety | jev | The content is primarily about evaluation methodology, including construct validity, multi-turn testing, and LLM-grader calibration, making Evals & Observability more specific; Security & AI Safety remains reasonable because the evaluations target harmful model behavior. |
| 128 | Nvidia just got caught with its pants down... | News | AI and Software / AI News & Launches | jev | The content is primarily current-events reporting about an alleged corporate and geopolitical scandal involving Nvidia, not AI technology or a product launch; B remains reasonable as AI-industry company news but is less precise. |
| 129 | What Jensen Huang’s Potential Ouster Could Mean for A.I. | News | AI and Software / AI News & Launches | candidate | This is AI-industry news about Nvidia’s leadership and the implications for the broader AI sector, making AI News & Launches the more specific fit. News is still reasonable because the central event is a current corporate-governance scandal. |
| 130 | No pipeline, no second copy: Querying Amazon S3 from Elasticsearch with ES\|QL | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | The content is about Elasticsearch data federation, S3 integration, authentication, and zero-ETL data querying, which fits non-AI software engineering, cloud, and database infrastructure. It does not concern retrieval-augmented generation, semantic search, embeddings, or other defining elements of Search, RAG & Vector DBs. |
| 131 | Investigating Gen Z's Sex Recession | Lifestyle | Film and Video | jev | The content investigates relationships, intimacy, loneliness, and technology’s effects on Gen Z’s personal lives, which fits Lifestyle. Film and Video concerns media or production itself, not merely a documentary-style video about a lifestyle issue. |
| 132 | São Paulo GP Driver Ratings | Lifestyle | News | candidate | The content is commentary and analysis of a current Formula 1 race, so News is the closest available category. Lifestyle is only a fallback and does not meaningfully describe sports coverage. |
| 133 | Pizza Pineapple Pineapple Pizza | Humor | Lifestyle | jev | The content uses comedic commentary to satirize the cultural dispute over pineapple on pizza, so Humor best captures its primary purpose. Although food can fall under Lifestyle, this is not primarily food advice or culinary content. |
| 134 | Your Agent Hates Your CLI - Ayush Bhardwaj, Allos AI | AI and Software / Coding Agents & Software Factories | AI and Software / MCP & Agent Interop | jev | The content analyzes coding agents’ CLI usage and proposes tool-design improvements for agent-driven development workflows, fitting Coding Agents & Software Factories. It does not substantially concern MCP, agent-to-agent protocols, or agent interoperability, so B’s topic is not reasonable. |
| 135 | Gemini 4 Carbon is Live! | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | The content analyzes a specific model’s capabilities, reasoning, benchmarks, cost, and performance, which fits Models, Training & Research more precisely. AI News & Launches is still reasonable because the analysis is framed around the model’s public release. |
| 136 | US vs China: Who Is Actually Winning The Chip War? (Jensen Huang Scandal) | News | AI and Software / AI News & Launches | jev | The content is primarily geopolitical current-affairs reporting about US–China chip controls and an alleged influence scandal, so News fits best. AI and Software is reasonable given the focus on NVIDIA AI chips, but AI News & Launches is less precise because this is not mainly a product or company launch. |
| 137 | The Jensen Huang Affair | News | AI and Software / AI News & Launches | jev | The content is primarily current-affairs reporting about espionage allegations, export policy, and corporate governance, making News the stronger category. AI News & Launches is still reasonable because NVIDIA and AI-industry policy are central, but it is not focused on an AI product or model launch. |
| 138 | World Records That Will Never Be Broken | Humor | Film and Video | tie | The content is primarily informational commentary about unusual world records, not comedy and not movies, television, filmmaking, or video production. Neither labeling reasonably captures its subject. |
| 139 | Can AI Agents Beat Wall Street at Predicting Earnings? - Ashwin Paranjape, Samaya AI | AI and Software / Evals & Observability | AI and Software / Agents & Harness Engineering | jev | The content primarily evaluates financial agents against analyst baselines using controlled, leakage-resistant benchmarks, making Evals & Observability the stronger topic. Agents & Harness Engineering is still reasonable because the point-in-time agent environment and its safeguards are discussed. |
| 140 | Training Your Own Agent Models With RL Is Now Practical - Jason Mancuso, Modal | AI and Software / Models, Training & Research | AI and Software / Agents & Harness Engineering | jev | The content centers on training agent models with reinforcement learning, including GRPO, sampling, asynchronous training, and distributed infrastructure, so Models, Training & Research is the more specific fit. Agents & Harness Engineering is reasonable because production agent harnesses and traces are key inputs, but agent architecture is not the main subject. |
| 141 | Why No One Agrees on What Their AI Tokens Cost - Pratyusha Duvvuri, Cisco | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Evals & Observability | candidate | The content primarily covers observability of AI token usage, costs, adoption, and spend attribution through a monitoring dashboard, which directly fits Evals & Observability. Enterprise personas and financial planning provide strategic context but are not the main subject. |
| 142 | OpenAI's GPT-6.2 PREVIEW Is INSANE! BEATS Opus 5.5 & Fable 5.5? | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | The content centers on benchmarking and comparing the capabilities of a specific model, which directly fits Models, Training & Research. AI News & Launches is also reasonable because the video reports on a rumored unreleased model, but it is less precise. |
| 143 | Engineering Agency out of the Happy Path — Matthew Jewkes, Standard Cybernetics | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Agents & Harness Engineering | candidate | The content primarily explains agent/automation architecture, exception routing, and engineering beyond the happy path, making Agents & Harness Engineering the stronger fit. AI Strategy & Forward-Deployed is still reasonable because it is an enterprise implementation case study involving domain-expert workflows. |
| 144 | I Let My Staff Upgrade the Office (They Almost Ruined It) | Lifestyle | Gadgets and Technology | jev | The content is primarily an office renovation and workspace makeover, which fits Lifestyle better than a gadget-focused category. Gadgets and Technology remains reasonable because smart lighting, automation controls, and tech-oriented furniture are significant parts of the upgrades. |
| 145 | You Use AI Every Week. Voters Just Said Not In My Backyard. | AI and Software / Inference & GPU Infrastructure | AI and Software / AI News & Launches | jev | The content primarily analyzes constraints on AI data-center construction, compute capacity, infrastructure investment, and market effects, which directly fits Inference & GPU Infrastructure. AI News & Launches is reasonable because it discusses a current industry development, but it is less specific to the subject matter. |
| 146 | Your Company Has No Model of Itself. Agents Can Build One - Joao Wenzel, Citadel Securitie | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | The content centers on an agent-built institutional memory that continuously maintains organizational context and beliefs, making Memory & Context Engineering the more specific fit. Agents & Harness Engineering is still reasonable because the proposed system uses an agentic architecture and state-estimation loop. |
| 147 | Did Claude Just Fix AI Overfitting? (OPAL) | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | candidate | The content primarily examines model training, optimization, overfitting, and experimental results, so Models, Training & Research is the stronger topic. Coding Agents is still reasonable because Claude dynamically rewrites optimizer code during training, but that is the mechanism rather than the main subject. |
| 148 | Weekend game dev with an agent swarm | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | The content emphasizes parallel agent orchestration, task dispatch, validation loops, and the kanban-based harness, making Agents & Harness Engineering the stronger fit. Coding Agents & Software Factories is also reasonable because the agents collaboratively built a complete software project. |
| 149 | Adding Draw Steel NPC decisions with Jev | AI and Software / Evals & Observability | AI and Software / Agents & Harness Engineering | jev | The content primarily evaluates an AI classifier using accuracy, latency, cost, and task-specific testing, making Evals & Observability the stronger topic. Agents & Harness Engineering is still reasonable because the classifier is being integrated into an LLM-driven NPC harness. |
| 150 | The components of agent memory | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | The content specifically focuses on agent memory design, consolidation, retrieval, and offline organization, which directly matches Memory & Context Engineering. Agents & Harness Engineering is broadly related but less precise. |
| 151 | How to Remove Music from Your AI Videos (Easy Tutorial) | AI and Software / Generative Media | Film and Video | jev | The tutorial centers on an AI audio-separation tool used in an AI filmmaking workflow, making AI and Software / Generative Media the more specific fit. Film and Video is reasonable but less precise. |
| 152 | The New Cinematic AI Film Workflow (What Actually Works) | AI and Software / Generative Media | Film and Video | jev | The content specifically teaches an AI-generated filmmaking workflow centered on generative image/video tools, making AI and Software with Generative Media the strongest taxonomy match. Film and Video is still reasonable because it covers filmmaking and substantial traditional post-production work, but it is less specific. |
| 153 | Your AI Agent Keeps Making the Same Mistakes - Sparsh Jain, CentralAgent AI | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | The content focuses specifically on experiential agent memory, context management, retrieval, updating, and forgetting, which directly matches Memory & Context Engineering. Agents & Harness Engineering is reasonable but less precise. |
| 154 | The Future of Video Production is Here! | AI and Software / Generative Media | Film and Video | jev | The content is primarily a tutorial comparing AI video-generation tools and workflows for creating realistic footage, which directly fits Generative Media. Film and Video is reasonable because the workflow concerns video production, but the taxonomy’s specific AI-media topic is the stronger match. |
| 155 | “Tesla Hater” Finally Tries Full Self Driving | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content primarily evaluates Tesla's AI-powered autonomous-driving system, which the taxonomy explicitly places under Robotics & Physical AI. Gadgets and Technology is reasonable because the video reviews a physical consumer vehicle, but it is less specific to the central focus on FSD. |
| 156 | Grimes Preview Clip \| Gods Don’t Give Gifts (2026) | Science Fiction and Fantasy | Film and Video | jev | The content is a film preview, but its defining subject is a dystopian speculative-fiction setting with invented cultures and terminology, making Science Fiction and Fantasy more specific. Film and Video remains a reasonable broader classification. |
| 157 | Opus 5.5 Designed This Robot. I Just Built It. (And It WORKS!) | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content centers on an AI-designed, computer-vision-enabled physical robot, directly matching Robotics & Physical AI. Gadgets and Technology is reasonable given the hands-on hardware build, but it is less precise about the content's AI robotics focus. |
| 158 | TypeScript Got Ported To Rust... And It's 3x Faster Than Go | AI and Software / Coding Agents & Software Factories | AI and Software / Software Engineering & DevOps | candidate | The main subject is a Rust implementation of the TypeScript compiler and its performance, making Software Engineering & DevOps the stronger topic. Coding Agents is still reasonable because AI agents were central to completing the port in three weeks. |
| 159 | No AI, No Search | News | AI and Software / AI News & Launches | candidate | This is a software/AI industry news roundup led by Google's integration of AI with Search, with additional browser and cybersecurity stories. The AI News & Launches topic is somewhat broad but fits better than the generic News category. |
| 160 | Our Smaller Model Beat Opus on Finance Tasks - Alexander Shevchenko, Ramp | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Models, Training & Research | candidate | The content primarily presents applied model research and technical results involving post-training, context compression, and model performance, making B the stronger fit. A remains reasonable because the framing concerns why an application company invests in applied AI research and deploys it in production. |
| 161 | Our 2026 Brazil GP predictions | Lifestyle | News | candidate | The content is timely sports commentary and predictions about an upcoming Formula 1 race, so News is the closest available category. Lifestyle does not reasonably describe its subject. |
| 162 | Building the AI Agent Is Easy. Proving It's Safe Isn't - Jonathan Osborne, NatWest | AI and Software / Evals & Observability | AI and Software / Security & AI Safety | jev | The talk primarily focuses on evaluating, testing, and monitoring an AI agent’s production reliability, making Evals & Observability the more specific fit. Security & AI Safety is also reasonable because prompt injection, customer harm, and regulated deployment safety are significant themes. |
| 163 | Without Caching, Your AI Agent Costs 10x More - George Cameron, Artificial Analysis | AI and Software / Inference & GPU Infrastructure | AI and Software / Agents & Harness Engineering | jev | The content primarily analyzes inference cost optimization through token pricing, prompt caching, and model selection, fitting Inference & GPU Infrastructure more closely. Agents & Harness Engineering is still reasonable because agent step counts and task execution patterns are central to the discussion. |
| 164 | Mexico GP Driver Ratings | Lifestyle | News | candidate | The content analyzes a recent Formula 1 race, making News the closest available category for current-event reporting and commentary. Lifestyle is only a fallback and poorly describes sports analysis. |
| 165 | Your AI Agents Shouldn't Care Where They Run - Nikhil Harithas, Factory | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | Although Droid is a coding agent, the content primarily covers agent runtimes, compute abstraction, identity, lifecycle management, and sandbox infrastructure applicable to any agent, making Agents & Harness Engineering more precise. |
| 166 | Time for a Rebrand | News | AI and Software / AI News & Launches | candidate | The content is a tech-industry news roundup focused largely on AI and software stories, making AI and Software more specific and accurate than general News. AI News & Launches reasonably fits its reporting-and-commentary format. |
| 167 | Florida Learjet Crash - Second by Second 3D Replay with ATC audio \| God's Eye View | Visual Effects | News | candidate | The content primarily documents and reconstructs a recent real-world aviation disaster, so News best captures its subject. The 3D reconstruction is a presentation method rather than the main topic, making Visual Effects unreasonable. |
| 168 | How our agent skills research, build, and test a complete Elastic integration | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | The content primarily describes a coordinator orchestrating specialist agents through research, coding, testing, and review, making Agents & Harness Engineering the stronger fit. Coding Agents & Software Factories is still reasonable because the agents produce and validate a complete software integration. |
| 169 | Debug a Slow Node.js App with OpenTelemetry, Elastic and AI | AI and Software / Software Engineering & DevOps | AI and Software / Evals & Observability | candidate | The content primarily demonstrates observability and tracing with OpenTelemetry and Elastic to diagnose application performance and failures, making Evals & Observability the more specific fit. Software Engineering & DevOps is also reasonable because it covers Node.js debugging and performance optimization, but it is broader. |
| 170 | I Don't Fear AI Slop. I Fear Untold Stories - Zack Proser, WorkOS | AI and Software / Automation & No-Code AI | AI and Software / AI News & Launches | jev | The content centers on an AI-powered Slack workflow that helps non-writers automate draft creation while retaining human review, fitting Automation & No-Code AI. It is not primarily news or launch commentary. |

## Every item

<details><summary>All 1000 items (Jev and Jina decision v1 (local 5090) labelings, verdict, latency)</summary>

| # | Title | Type | Jev | Jina decision v1 (local 5090) | Verdict | Jev ms | Jina decision v1 (local 5090) ms |
|---|---|---|---|---|---|---|---|
| 1 | Our Agents Shipped 6,000 PRs. Now They Build Features — Alex Lebedev, PostHog | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 238 | 300 |
| 2 | Introducing Lyria 4 in Google Flow Music | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 250 | 548 |
| 3 | A more helpful creative agent in Google Flow | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 266 | 133 |
| 4 | Fyre and Doomsday | video | History | Film and Video | jev | 169 | 499 |
| 5 | Look at Me. I Am The ISP Now | video | Gadgets and Technology | Gadgets and Technology | same | 236 | 648 |
| 6 | Who Actually Runs a D&D Game? | video | Tabletop RPG | Tabletop RPG | same | 170 | 561 |
| 7 | I Tested ChatGPT's Skydive. What You Need to Know. | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 113 | 675 |
| 8 | Mothership Has a Ship Problem | video | Tabletop RPG | Tabletop RPG | same | 128 | 600 |
| 9 | Ideogram 4.6 & Ming Image 0.2 in ComfyUI \| 13 Design Workflows (Ep47) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 119 | 600 |
| 10 | GitHub's #1 Trending Repo Just Changed How To Make 3D Models | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 143 | 507 |
| 11 | Set up an Amazon S3 dataset in Kibana, with no JSON and no Dev Tools | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | 136 | 468 |
| 12 | Every Tudor Black Bay in One Room - A Guide to the Current Collection | video | Gadgets and Technology | Lifestyle | jev | 161 | 391 |
| 13 | Why The AI Your Company Gave You Feels So Bad. | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 146 | 381 |
| 14 | Warning: This Pull Request Contains Graphic Content — Stephen Chin & Cassandra Chin | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 147 | 387 |
| 15 | The Toll of E.P.A. Rollbacks in One Texas Town | podcast_episode | News | News | same | 146 | 445 |
| 16 | What xQc Gets Right About AI | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 135 | 354 |
| 17 | DeepSeek V4.1 Flash is INSANE, OpenAI Skydive Solved Computer Use, Kling 4.5 & Grok 4.8! A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 122 | 186 |
| 18 | GPT 6.3 Astra just mogged everyone | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 182 | 198 |
| 19 | Our Most Worn Watches of the Year for 2026 (Over 40 Creators Featured) | video | Lifestyle | Lifestyle | same | 143 | 198 |
| 20 | What's With All The Outages? | video | AI and Software / AI News & Launches | News | jev | 166 | 204 |
| 21 | Multiplayer Software Factories — Patrick Debois, Tessl | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 146 | 189 |
| 22 | OpenAI Just Dropped GPT-6.3 Astra Persistent Mode (What Each Level Unlocks) | video | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | 154 | 314 |
| 23 | I Cancelled Every Cloud Subscription | video | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | 141 | 186 |
| 24 | Watergate: Nixon Realises He is Completely Screwed | video | History | History | same | 161 | 199 |
| 25 | Did GPT 6.3 Astra just save OpenAI? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 165 | 234 |
| 26 | I'm Begging You to Start This AI Business in 2027 | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 250 | 198 |
| 27 | DLL Search Order Hijacking Explained with a Real Attack on Our EDR | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 135 | 236 |
| 28 | The Creepiest Phone Calls Ever Recorded | video | History | History | same | 161 | 190 |
| 29 | IN subqueries break out of the WHERE clause in ES\|QL | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 149 | 186 |
| 30 | Anthropic Just Set a Trap for Claude | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 120 | 192 |
| 31 | Nanbeige4.3-3B vs MiniCPM5-15B-A2.5B: Why the Smaller Model Is Slower | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 142 | 206 |
| 32 | Do it All with Devin — Charlie Meyer & Giovanni D'Antonio, Cognition | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 284 | 189 |
| 33 | Our reaction to Fred Vasseur leaving Ferrari | podcast_episode | News | News | same | 157 | 209 |
| 34 | SaaS is officially dead...1 prompt to make your own app stack | video | AI and Software / Automation & No-Code AI | AI and Software / Coding Agents & Software Factories | candidate | 162 | 198 |
| 35 | How a Tiny Chip Became America’s Biggest Weapon | podcast_episode | News | AI and Software / AI News & Launches | candidate | 156 | 190 |
| 36 | Ranking EVERY 2027 F1 circuit with Carlos Sainz | podcast_episode | Lifestyle | Lifestyle | same | 194 | 271 |
| 37 | Gemini 4 Krypton Will Be HUGE! GPT-6.5 Astra LEAKED?! Claude Opus Next & DeepSeek V5! AI N | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 181 | 380 |
| 38 | OK Go DEBUNK | video | Visual Effects | Visual Effects | same | 158 | 193 |
| 39 | Fitbit for watch collectors ⌚ | video | Gadgets and Technology | Gadgets and Technology | same | 980 | 200 |
| 40 | Dawn of War 4 Guide: Adeptus Mechanicus - Beginner Build Order & Basics | video | Science Fiction and Fantasy | Tabletop RPG | jev | 137 | 315 |
| 41 | Fitbit Air after 120 days: Done with watches! | video | Gadgets and Technology | Gadgets and Technology | same | 157 | 204 |
| 42 | Someone Built Claude Code, but for Hacking | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 158 | 184 |
| 43 | Answer the Call - Talking About PVP on Nyx 1 \| Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 119 | 297 |
| 44 | Nobody Knew Anthropic Was This Far Ahead | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 144 | 225 |
| 45 | Agentic Code Review with Omnigent — Elise Gonzales & Bradford Chang, Databricks | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 166 | 185 |
| 46 | How FAST Can You Go Until You DIE? | video | Science Fiction and Fantasy | Visual Effects | tie | 153 | 186 |
| 47 | You Can't Vibe Code Your Business Rules Into Lean | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 163 | 195 |
| 48 | Costco Knows Something I Don't | video | Gadgets and Technology | Gadgets and Technology | same | 144 | 216 |
| 49 | People Aren't Buying Luxury Watches, Here's Why | video | Lifestyle | Lifestyle | same | 142 | 185 |
| 50 | 15 Mind Blowing Ways to Use Claude in 2027 | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 147 | 187 |
| 51 | Insane GitHub Repos You Need To Use Right Now | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 366 | 236 |
| 52 | Anthropic: "Your CLAUDE.md Is Making Claude Worse" | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 184 | 435 |
| 53 | Keep the Harness, Own Your Inference — Francisco Javier Arceo, Baseten | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | 184 | 496 |
| 54 | HARU-122B - Same Voice AI, 30x Bigger Brain | video | AI and Software / Voice AI | AI and Software / Voice AI | same | 240 | 505 |
| 55 | 2026 Was the Year of … | podcast_episode | News | News | same | 168 | 484 |
| 56 | Google Just Solved the Biggest Problem With AI Images | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 307 | 414 |
| 57 | GPT-6.3 Astra vs Claude Fable 5.2: We Finally Have a New KING? (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 231 | 332 |
| 58 | GPT 6.3 Astra, HappyWan, Nano Banana 3, Vidu S3, ACE Music: AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 208 | 355 |
| 59 | AI Just Turned Learning Into a Video Game | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 162 | 400 |
| 60 | Every Type of Jacket Explained | video | Lifestyle | Lifestyle | same | 127 | 478 |
| 61 | Our Most Worn Watches of the Year for 2026 (Over 40 Creators Featured) | video | Lifestyle | Lifestyle | same | 198 | 347 |
| 62 | I Abruptly Stopped Drinking Caffeine And This Happened | video | Lifestyle | Lifestyle | same | 124 | 426 |
| 63 | What It Takes to Run a Company on Agent Swarms — Karan Vaidya, Composio | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 169 | 320 |
| 64 | I’ve Seen the Future and the Future is GOOD | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 145 | 394 |
| 65 | VFX Artists React to Bad & Great CGi 254 ft. Kane Parsons | video | Visual Effects | Visual Effects | same | 154 | 382 |
| 66 | 100x Engineer: The Claude Code Skill That Sounds Too Good to Be True | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 138 | 401 |
| 67 | 5 Controversial Things That Have Made My Life Better | video | Lifestyle | Lifestyle | same | 152 | 383 |
| 68 | Earning Autonomy: From Missions to Workstreams — Luke Alvoeiro, Factory | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 212 | 346 |
| 69 | Squadron 42 Skipped The Game Awards \| It Probably Shouldn't Have | video | Science Fiction and Fantasy | News | jev | 171 | 380 |
| 70 | Don't fly a Reclaimer solo until you watch this! Star Citizen | video | Science Fiction and Fantasy | Tabletop RPG | jev | 204 | 390 |
| 71 | Horu - This Space Empire Game Could Change Everything! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 132 | 398 |
| 72 | Sarah Huckabee Sanders Says MAGA Isn’t Dead | podcast_episode | News | News | same | 199 | 327 |
| 73 | Touring the Smart Homes of my Enemies + BIG NEWS | video | Gadgets and Technology | Gadgets and Technology | same | 130 | 371 |
| 74 | Why Random Numbers In Code Are Impossible | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 134 | 414 |
| 75 | Submit to Verification. | video | News | News | same | 168 | 187 |
| 76 | Nvidia's Driver Is Open Source Now (Sort Of) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 169 | 195 |
| 77 | I Tested GPT-6.3 Astra. What You Need to Know. | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 157 | 193 |
| 78 | 433 - Decagone (Preview) | podcast_episode | Tabletop RPG | Tabletop RPG | same | 162 | 189 |
| 79 | I tested Google's Gemini AI glasses. It got weird | video | Gadgets and Technology | Gadgets and Technology | same | 156 | 184 |
| 80 | I Went Viral for Driving Coast-to-Coast. This Is the Real Story Since | video | Lifestyle | Lifestyle | same | 155 | 196 |
| 81 | Star Citizen...A Game For 30+ Year Olds | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 155 | 186 |
| 82 | Elite Dangerous Is 12 Years Old and REFUSES to Die | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 208 | 197 |
| 83 | Introducing Point to Point \| Rivian | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 139 | 187 |
| 84 | OpenAI Is So Back | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 144 | 198 |
| 85 | GPT-6.3 Astra is on ANOTHER LEVEL! OpenAI's Best AI Model! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 147 | 201 |
| 86 | Forget AGI. You're Surrounded by Low-Hanging Fruit — Lucas Meijer | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 152 | 186 |
| 87 | I Became a Gunner for an Ace Pilot in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 143 | 203 |
| 88 | wtf is Unhobbling & why your agent harness is holding Claude back | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | 166 | 378 |
| 89 | Midjourney V9 Stuns, Nano Banana 3 & a FREE AI Video Fix! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 141 | 323 |
| 90 | The company that guards your secrets just lost its own... | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 177 | 263 |
| 91 | I Found the Cheapest RAM (It's a scam) | video | Gadgets and Technology | Gadgets and Technology | same | 153 | 405 |
| 92 | 3 Brand New Claude Features - Explore, Profiles, and Apps | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 161 | 375 |
| 93 | O Block, 5 Years Later | video | News | News | same | 203 | 333 |
| 94 | PromQL in Elasticsearch: Vector matching, label_replace, and 9 more functions | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 216 | 180 |
| 95 | Andor is the Star Wars campaign I’ve always wanted | video | Tabletop RPG | Tabletop RPG | same | 187 | 211 |
| 96 | Harvest now, decrypt never: Post-quantum TLS is on by default in Elasticsearch | article | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 164 | 198 |
| 97 | Is Motorola ACTUALLY Back? | video | Gadgets and Technology | Gadgets and Technology | same | 144 | 221 |
| 98 | This Tiny Line of Code Crashes Computers in Seconds | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 199 | 189 |
| 99 | Emberverse and the Pre-Technological Mind | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 150 | 233 |
| 100 | Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 210 | 186 |
| 101 | Laravel did what? | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 139 | 260 |
| 102 | The Chips at the Center of Everything | podcast_episode | News | Gadgets and Technology | jev | 143 | 386 |
| 103 | The Supreme Court Weighs In on Third-Country Deportations | podcast_episode | News | News | same | 152 | 199 |
| 104 | Claude Model 7 + Anthropic RSI, GPT-6.3 Astra TODAY! & Superintelligence by 2028! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 171 | 278 |
| 105 | Orca Bots: Always-On AI Bots on Your Own Machine | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 129 | 405 |
| 106 | Skaldova Season 2 - Ep. 9: The Night That Won't End | podcast_episode | Tabletop RPG | Tabletop RPG | same | 169 | 382 |
| 107 | Master 97% of Claude Duet in Under 23 Minutes | video | AI and Software / Automation & No-Code AI | AI and Software / Agents & Harness Engineering | jev | 151 | 261 |
| 108 | New FREE local "Nanobanana" is here. 4K + precise editing | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 132 | 411 |
| 109 | Nano Banana 3 Is Here, And It's a Beast! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 137 | 455 |
| 110 | What Your AI Doesn't Know: The Latest Trends in Agent Searches — Jeffrey Pinner, Exa | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 163 | 193 |
| 111 | This profession reveals a lot about the state of the galaxy... | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 157 | 186 |
| 112 | Watergate: The Most Unnecessary Break-in in Political History | video | History | History | same | 142 | 233 |
| 113 | Anthropic Engineer Just Released A New Way Of Using Claude Code | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 186 | 189 |
| 114 | My New TV is a SCAM | video | Gadgets and Technology | Gadgets and Technology | same | 245 | 322 |
| 115 | ComfyUI Load Image Explained: Mask Editor, Masks and Load Images from Folder | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 140 | 185 |
| 116 | Every Proof That Kills Encryption, Ranked | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 208 | 183 |
| 117 | How to Make AI Video Look Like a Real Movie (HappyWan Breakdown) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 513 | 202 |
| 118 | One ES\|QL command, zero reindexing: Vector search on data Elasticsearch never embedded | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 141 | 180 |
| 119 | Your Boss Wants An AI Swarm Because Anthropic Used 16 Agents To Build A Compiler. Now What | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 167 | 190 |
| 120 | Building a Safe Software Factory — Andrew Finch, Sonar | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 221 | 186 |
| 121 | From Schumer to A.O.C.: The Democrats’ Generational Shift | podcast_episode | News | News | same | 130 | 273 |
| 122 | GPT-6.3 Astra TODAY!?, Gemini 4 Gallium, DeepSeek V5 Incoming, & Claude Sonnet 5.6! AI NEW | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 142 | 215 |
| 123 | NASAs Insane Rules for Code That Can't Crash | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 134 | 229 |
| 124 | Reacting to our 2026 F1 Championship table predictions | podcast_episode | Lifestyle | News | candidate | 162 | 204 |
| 125 | Delete Your Prompts | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 179 | 185 |
| 126 | Nice One, Microsoft | video | News | AI and Software / AI News & Launches | candidate | 157 | 219 |
| 127 | Why Every Influencer Is Suddenly Going Broke At The Same Time | video | News | News | same | 153 | 212 |
| 128 | Members Only Videos are a HUGE Problem on YouTube | video | Film and Video | AI and Software / AI News & Launches | jev | 166 | 200 |
| 129 | The 10 Most Embarrassing Open Issues on GitHub | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 142 | 221 |
| 130 | Claude just claimed 8 more unsolved Math problems... | video | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | jev | 174 | 204 |
| 131 | 🚨🚨 Building A Game That Is Out Of This World 🚨🚨 #ad | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 214 | 205 |
| 132 | I Tested Rivian’s New Self-Driving...Did They Finally Do It? | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 156 | 219 |
| 133 | Stop Rambling: The 3-2-1 Speaking Trick That Makes You Sound Like A CEO | video | Lifestyle | Lifestyle | same | 265 | 202 |
| 134 | I Tried Rivian's Point to Point Autonomy: Here's What Happened | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 167 | 205 |
| 135 | Rivian Gave me Access to Their Self Driving - It’s Impressive | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 163 | 222 |
| 136 | My First Rivian Point To Point Ride! Incredible Progress Shown On The Hardest Route I Coul | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 170 | 188 |
| 137 | all "Political Debate" content is just this... | video | Humor | Humor | same | 147 | 206 |
| 138 | AFK Engineering (Part 3): Gemini Audio & Live API — Thor Schaeff, Google DeepMind | video | AI and Software / Voice AI | AI and Software / Voice AI | same | 202 | 202 |
| 139 | Vietnam: How Nixon’s Dirty Tricks Sabotaged Peace in 1968 | video | History | History | same | 176 | 216 |
| 140 | AFK Engineering (Part 2): Gemini Managed Agents — Philipp Schmid, Google DeepMind | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 175 | 183 |
| 141 | Claude Just Released the New Rules of How to Prompt it | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 199 | 324 |
| 142 | AI ruined google docs. I removed it. | video | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | 149 | 200 |
| 143 | Claude Fable 5.2 Changed Motion Graphics Forever | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 145 | 214 |
| 144 | Elasticsearch ES\|QL HIGHLIGHT: One query to mark them all | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 172 | 182 |
| 145 | AI Motion Graphics Showdown: Claude vs Gemini vs ChatGPT | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 342 | 204 |
| 146 | Fall of Atlantis - RPG Review | video | Tabletop RPG | Tabletop RPG | same | 150 | 224 |
| 147 | Google Just Turned Human Cells Into Tokens (CellGemma) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 157 | 202 |
| 148 | AFK Engineering (Part 1): From Terminal to Remote Agents — Ivan Leo, Google DeepMind | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 145 | 199 |
| 149 | Jess Lanzillo on D&D and White Wolf! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 145 | 219 |
| 150 | #271. Critical Role LIVE ACTION Movie! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 190 | 200 |
| 151 | Inside the Freakout Over Encryption | podcast_episode | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 160 | 194 |
| 152 | Claude Opera 5.6 LEAK? GPT-6.3 Astra Incoming, Nano Banana 3 & Gemini 4 Krypton! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 134 | 350 |
| 153 | AI Is Already Editing YouTube Videos | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 204 | 186 |
| 154 | Nano Banana 3 + Claude PRINTS the Most Beautiful Web Designs | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 132 | 278 |
| 155 | Music Assistant is WAY More Powerful Than I Thought! | video | AI and Software / Automation & No-Code AI | Gadgets and Technology | jev | 181 | 295 |
| 156 | I tested EVERY single IP KVM | video | Gadgets and Technology | Gadgets and Technology | same | 112 | 273 |
| 157 | One Switch To Rule Them All? TESmart 8K KVM Review (Long Term Test Review) | video | Gadgets and Technology | Gadgets and Technology | same | 149 | 284 |
| 158 | The Real Reason RAM Is So Expensive Right Now | video | Gadgets and Technology | Gadgets and Technology | same | 133 | 226 |
| 159 | Build Your Own Agent Harness with eve and Vercel — Owen Kephart, Vercel | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 198 | 270 |
| 160 | Giving My Kids the ONLY Affordable PC Upgrade | video | Gadgets and Technology | Gadgets and Technology | same | 214 | 336 |
| 161 | Here's why the OSR is unstoppable | video | Tabletop RPG | Tabletop RPG | same | 158 | 393 |
| 162 | Can you light a fire with moonlight? | video | Humor | Humor | same | 141 | 222 |
| 163 | The Mark of Caine | video | Film and Video | Film and Video | same | 132 | 227 |
| 164 | Is Your Fleet Ready for Ground Vehicle Play in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 163 | 205 |
| 165 | 2026 was freakin nuts for D&D | video | Tabletop RPG | Tabletop RPG | same | 128 | 251 |
| 166 | Bringing Nano Banana 3 to Google Flow | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 153 | 330 |
| 167 | Abu Dhabi GP Driver Ratings | podcast_episode | Lifestyle | News | candidate | 155 | 395 |
| 168 | This RPG Makes D&D's Magic Look Like Childs Play | video | Tabletop RPG | Tabletop RPG | same | 145 | 395 |
| 169 | 900 Free 3D Models in ComfyUI \| Turn Clay into Realistic Images (Ep46) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 201 | 327 |
| 170 | The 10 AI Skills That Will Create Millionaires in 2027 | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 226 | 322 |
| 171 | Teaching an agent to dream: The four memory APIs in Elastic Context Engine | article | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 130 | 414 |
| 172 | Elastic nightshift AI SRE: from alert to root cause and fix | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 140 | 387 |
| 173 | Who Survived the Great Dying – and Why | video | History | History | same | 153 | 257 |
| 174 | 7 AI Predictions For 2027 (And Why You Can Stop Chasing Every Release) | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 147 | 210 |
| 175 | Google's New Way Of Designing With AI Is Actually Insane | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 180 | 186 |
| 176 | Welcome to Age of Dragons! | video | Tabletop RPG | Tabletop RPG | same | 147 | 279 |
| 177 | I Tested IBM’s Free Docling V2 Models on 110 Pages | video | AI and Software / Models, Training & Research | AI and Software / Search, RAG & Vector DBs | candidate | 129 | 197 |
| 178 | The Rise of the Agent Workforce: Rethinking Agent Infrastructure — Ankit Mathur, Databrick | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 180 | 200 |
| 179 | A Rare Microsoft Win | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 140 | 223 |
| 180 | The Gen Z Car Hack: Buy in Texas, Pay $800 to Ship It, and Skip the Dealer Markup \| Networ | video | Lifestyle | Lifestyle | same | 216 | 329 |
| 181 | 10 Fitbit Air Features You NEED To Know! | video | Gadgets and Technology | Gadgets and Technology | same | 131 | 269 |
| 182 | iPhone Duo: After the Hype, Is It STILL Worth It? | video | Gadgets and Technology | Gadgets and Technology | same | 226 | 246 |
| 183 | Sold My 2022 Rivian R1T Quad to Carvana!! Best Truck Ever @Rivian #rivian #r1t | video | Gadgets and Technology | Gadgets and Technology | same | 208 | 595 |
| 184 | Divinity Is Trying To Top Baldurs Gate 3 - Luke Reacts | video | Tabletop RPG | Tabletop RPG | same | 147 | 343 |
| 185 | I Stopped Wearing The Apple Watch (Here's What Happened) | video | Gadgets and Technology | Gadgets and Technology | same | 141 | 666 |
| 186 | The Secret Money Behind Trump’s D.C. Makeover | podcast_episode | News | News | same | 188 | 546 |
| 187 | HappyWan: The Best AI Video Model Yet? 45 Seconds, Sound & Dialogue in ONE Generation! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 140 | 595 |
| 188 | Episode 46 \| Jenny White \| Strategic Account Director at Televerde | podcast_episode | Lifestyle | AI and Software / AI Strategy & Forward-Deployed | jev | 139 | 571 |
| 189 | Photo to Searchable Text in One Request: jina-ocr-v1 on Elastic | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 133 | 534 |
| 190 | They’re finally doing it | video | News | AI and Software / AI News & Launches | jev | 135 | 522 |
| 191 | Blackwatch Command - Total War Meets Stellaris in Space! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 127 | 595 |
| 192 | I Asked Reddit What They Wanted to Know About Car Dealers | video | Lifestyle | Lifestyle | same | 163 | 547 |
| 193 | One Planet Cost Me 12 Ships \| Total War in Space Meets Empire at War \| Blackwatch Command  | video | Science Fiction and Fantasy | Tabletop RPG | jev | 212 | 197 |
| 194 | Why Battle For Middle Earth Is Better Than Ever In 2026 (Lord of the Rings RTS) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 155 | 326 |
| 195 | Doug DeMuro Thinks The Rivian R2 is the Best EV Ever? | video | Lifestyle | News | candidate | 128 | 201 |
| 196 | 10 Incredible New RTS Mods You Need to Try! | video | Lifestyle | Tabletop RPG | jev | 160 | 206 |
| 197 | You're Not Behind: Why Everyone SEEMS To Have More Money Than You | video | Lifestyle | Lifestyle | same | 133 | 405 |
| 198 | Seth Green explains the hilarious "Mara Jade" George Lucas freak-out video! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 152 | 207 |
| 199 | PHP's biggest defender just rebuilt his life's work in Rust... | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 182 | 217 |
| 200 | I deleted 90% of my harness (And It Got Better) — Philipp Schmid, Google DeepMind | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 157 | 201 |
| 201 | HappyWan is 2.5x Cheaper Then Seedance 2.5 - Is It Better? | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 234 | 222 |
| 202 | Your Friend’s Parents Are Paying For Their Stuff | video | Lifestyle | Lifestyle | same | 168 | 195 |
| 203 | Car Dealerships Are Finally Facing the Consequences | video | News | News | same | 162 | 197 |
| 204 | How Elasticsearch ES\|QL queries files on S3 without indexing | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | 148 | 440 |
| 205 | Pomelli can now turn your photos and video clips into short promo videos. | article | AI and Software / Generative Media | AI and Software / AI News & Launches | candidate | 220 | 306 |
| 206 | The World's First 4K Monitor Was INSANE | video | Gadgets and Technology | Gadgets and Technology | same | 124 | 209 |
| 207 | The Darién Gap: The Deadliest Jungle On Earth | video | News | History | jev | 196 | 187 |
| 208 | The Wildest AI Film Trailer You'll See Today: Terminator Dragon (HappyWan) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 165 | 302 |
| 209 | A Comprehensive Guide to the Tudor Black Bay In Switzerland - Over 20 Watches Discussed | video | Lifestyle | Lifestyle | same | 156 | 189 |
| 210 | Define Kibana data views and Discover sessions as code, and ship them through CI/CD | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 229 | 179 |
| 211 | AI Filmmaker Explains: AI Video Is the Biggest Opportunity of 2027 | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 138 | 401 |
| 212 | One Rule, One Throwaway Skill: Agent Migrations with ast-grep — Justin Poehnelt, Helen’s F | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 156 | 181 |
| 213 | Star Citizen Still Sabotages Its Own Most Amazing Moments (Ft. For Science) | video | Science Fiction and Fantasy | Tabletop RPG | jev | 165 | 202 |
| 214 | El Niño Is Here, and It’s Brutal | podcast_episode | News | News | same | 128 | 209 |
| 215 | GPT-6.3 Astra HUGE Leak, DeepSeek V5 Incoming, Gemini 4 Max & NEW Gemini Pixelbots! AI NEW | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 179 | 284 |
| 216 | Claude Code Can Now "Watch" Videos... But There's a Catch | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 166 | 184 |
| 217 | Is Motorola... Back? | video | Gadgets and Technology | Gadgets and Technology | same | 160 | 416 |
| 218 | Machine Trust — CJ Avilla, Anthropic | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 173 | 217 |
| 219 | Abu Dhabi GP Race Review | podcast_episode | News | News | same | 168 | 187 |
| 220 | Answer the Call - Talking Ground Vehicles in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 150 | 215 |
| 221 | How Nixon’s Paranoia Paved the Road to Watergate | video | History | History | same | 140 | 222 |
| 222 | I Invented an Instrument That PLAYS the WIND! | video | Gadgets and Technology | Gadgets and Technology | same | 130 | 229 |
| 223 | What really happens in a projector factory… | video | Gadgets and Technology | Gadgets and Technology | same | 147 | 208 |
| 224 | Leopold Aschenbrenner's 2027 Predictions Miss How Companies Actually Change. | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 129 | 223 |
| 225 | Tesla Owner Drives the 2027 BMW X5 - This Ruined Me | video | Lifestyle | Gadgets and Technology | candidate | 115 | 258 |
| 226 | Once in a Lifetime // Talking Heads // POMPLAMOOSE | video | Film and Video | Film and Video | same | 141 | 185 |
| 227 | How NPCs see players doing speedruns: | video | Humor | Humor | same | 136 | 213 |
| 228 | The Sunday Drive Ep. 1 - Rivian Autonomy and AI Day | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 133 | 221 |
| 229 | I Investigated The Weight Loss Drug Epidemic | video | Lifestyle | Lifestyle | same | 223 | 198 |
| 230 | This 22 MB AI Can See Everything! (Mirage) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 172 | 188 |
| 231 | Cursor Engineer's Fastest Growing Repo Is The Best Claude Code System | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 110 | 186 |
| 232 | This "wizard" thinks he ISN’T getting the death penalty. | video | Humor | Humor | same | 154 | 294 |
| 233 | RJ Scaringe: Self-Driving Cars, Next 10 years Changes EVERYTHING, Robots, AI impacts Socie | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 118 | 258 |
| 234 | How This Movie Erased Rome for 36 Years | video | Film and Video | Film and Video | same | 143 | 229 |
| 235 | RivianOS 2 \| Rivian | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 172 | 385 |
| 236 | Atlas VTT \| Free, Open-Source Virtual Tabletop Inside Obsidian (Open Beta Trailer) | video | Tabletop RPG | Tabletop RPG | same | 173 | 377 |
| 237 | Scaling charging for R2 and beyond \| Rivian Adventure Network | video | Gadgets and Technology | Gadgets and Technology | same | 166 | 358 |
| 238 | The Silmarillion in 30(ish) Minutes | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 137 | 402 |
| 239 | The 100-Year Plan to Transform Scotland | video | News | Lifestyle | candidate | 153 | 333 |
| 240 | What HIMYM Understands About Being Lonely That Nobody Else Does | video | Film and Video | Film and Video | same | 160 | 369 |
| 241 | Could a Victorian Child Survive Taco Bell? | video | Humor | Humor | same | 146 | 194 |
| 242 | The Problem with the Naboo Starfighter in the Phantom Menace | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 158 | 195 |
| 243 | This is the actual SIZE of the BUILDING from FICTION! 😱🤯(3D Comparison) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 154 | 179 |
| 244 | Everything We Knew About T. Rex Is Wrong | video | History | History | same | 170 | 189 |
| 245 | Inference Engineering for Coding Agents — Philip Kiely, Baseten | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Coding Agents & Software Factories | jev | 163 | 227 |
| 246 | Unlimited SVG - OCR Learns to Draw | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 215 | 247 |
| 247 | Scalpers Are Finally Losing Everything | video | News | News | same | 153 | 246 |
| 248 | The End of the Cybertruck, a Culture War on Wheels | podcast_episode | News | Gadgets and Technology | jev | 128 | 339 |
| 249 | Gemini 4 Cobalt & Gluon, Claude Sonnet 5.6 Next Week, Anthropic Model 5 & Grok 4.8! AI NEW | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 139 | 230 |
| 250 | Dario is at it again... | video | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | candidate | 161 | 199 |
| 251 | Cryptography crisis, exotic spheres, Minimax M4, Qwen4 35B, Gemini 4 Live: AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 166 | 208 |
| 252 | Docker made a VM?? (Docker Sandboxes) | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 168 | 186 |
| 253 | The Empire Strikes Back Is NOT the Movie You Remember | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 137 | 218 |
| 254 | Things I Didn't Know About Money Until I Married a CFP | video | Lifestyle | Lifestyle | same | 180 | 198 |
| 255 | 61 Simple Things Everyone Should Have in Their Home | video | Lifestyle | Lifestyle | same | 136 | 202 |
| 256 | A Field Guide to Agent Shapes: From Long-Horizon to Open-Ended — Yacine Mahdid, Datadom | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 185 | 220 |
| 257 | This AI Operating System Is Smaller Than This Thumbnail (llm.asm) | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 189 | 222 |
| 258 | AI News: One of the Wildest Weeks of the Year | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 166 | 240 |
| 259 | Reaction to Abu Dhabi GP qualifying | podcast_episode | News | Film and Video | jev | 139 | 272 |
| 260 | VFX Artists React to Bad & Great CGi 253 ft. Lorne Peterson | video | Visual Effects | Visual Effects | same | 162 | 204 |
| 261 | Your CPU has a COOLER BUILT IN | video | Gadgets and Technology | Gadgets and Technology | same | 175 | 334 |
| 262 | We Tested the 115" TV Built for Millionaires | video | Gadgets and Technology | Gadgets and Technology | same | 205 | 215 |
| 263 | Why the Palm Springs Housing Market Crashed | video | Lifestyle | Lifestyle | same | 198 | 187 |
| 264 | Under 40 Hours! Porsche Taycan Cannonball Run - Pushing For The NY To LA Electric Record | video | Gadgets and Technology | Lifestyle | jev | 142 | 208 |
| 265 | "Broke From Gooning!" Caleb Hammer Exposes The Purchases Destroying This Generation│Jack N | video | Lifestyle | Lifestyle | same | 191 | 193 |
| 266 | No Wonder He Played Villains So Well... | video | Film and Video | Film and Video | same | 176 | 192 |
| 267 | Jack Black Explains Why He Stormed Off The Set Of “Tropic Thunder” \| Conan O'Brien Needs A | video | Humor | Humor | same | 230 | 299 |
| 268 | SpaceX Engineer Explains: The New Rules of Building With AI | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 162 | 207 |
| 269 | The Rivian R2 After 5000 Miles - A Frustratingly Good Car | video | Gadgets and Technology | Gadgets and Technology | same | 162 | 204 |
| 270 | MKBHD Reviews My Cars \| Garage Reveal | video | Lifestyle | Lifestyle | same | 152 | 258 |
| 271 | Why Ramsey Would NEVER Hire Caleb Hammer \| George Kamel | video | Lifestyle | Lifestyle | same | 138 | 218 |
| 272 | Judgement Is the Last Job — Ishaan Dey, Google DeepMind | video | AI and Software / Agents & Harness Engineering | AI and Software / AI Strategy & Forward-Deployed | candidate | 125 | 185 |
| 273 | Star Citizen is Finally Introducing a "Long Lost" Feature From 8 Years Ago | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 216 | 186 |
| 274 | I Just Bought 10,000 Shares of Rivian. Here’s Why I’m Not THAT Crazy | video | Lifestyle | News | jev | 262 | 197 |
| 275 | Ladybird Is Here... And It's Not Another Chrome Clone | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 189 | 181 |
| 276 | The 2 GREATEST D&D Adventures From EVERY Edition! | video | Tabletop RPG | Tabletop RPG | same | 211 | 184 |
| 277 | Overloaded by Slop \|\| CheckPoint 656 | video | News | News | same | 123 | 219 |
| 278 | Plug-in Solar Is Insane. | video | Gadgets and Technology | Gadgets and Technology | same | 143 | 220 |
| 279 | Anvil Liberator Review \| Star Citizen 4.10 4K Gameplay | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 129 | 205 |
| 280 | I Rewatched Disney’s Star Wars It’s Worse Than You Remember | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 161 | 193 |
| 281 | I hacked Alexa!!! NO MORE ADs | video | AI and Software / Automation & No-Code AI | Gadgets and Technology | jev | 141 | 260 |
| 282 | Jesse Eisenberg Is Trying to Be Good, but Fame Keeps Getting in the Way | podcast_episode | Lifestyle | Film and Video | jev | 134 | 183 |
| 283 | MiniMax M4 is INSANE! Powerful, Fast & Cheap! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 154 | 197 |
| 284 | VFX Artists React to Bad & Great CGi 253 ft. Lorne Peterson [EXTENDED] | video | Visual Effects | Visual Effects | same | 143 | 171 |
| 285 | Uh... Is Encryption Broken Now? | video | News | AI and Software / Security & AI Safety | candidate | 156 | 360 |
| 286 | UPDATED: The New Job of the Data Team Is Providing Context to AI — George Fraser, Fivetran | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 106 | 318 |
| 287 | AI Agents Are Reverse-Engineering Apps. This Tool Fights Back (BLA) | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 163 | 257 |
| 288 | 432 - World of Warcraft Gameplay Expansion | podcast_episode | Tabletop RPG | Tabletop RPG | same | 170 | 184 |
| 289 | The Future of Bounty Hunting in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 159 | 194 |
| 290 | Stop Prompting, Start Delegating — Ross Cefalu & Dex Horthy, Factory | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 136 | 186 |
| 291 | SaltEMike Reacts to Star Citizen \| Behind the Ships: Ground Vehicles in Alpha 5.0 | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 166 | 183 |
| 292 | Purging The Witch Wood of Godless Horrors \| BODYCAM | video | Science Fiction and Fantasy | Film and Video | jev | 151 | 188 |
| 293 | This Is The Only Claude Code Tutorial You Ever Need | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 148 | 184 |
| 294 | Reaction to Abu Dhabi GP practice | podcast_episode | News | News | same | 143 | 186 |
| 295 | I tried Amazon's new open-weight model... can it beat China? | video | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | jev | 333 | 201 |
| 296 | Claude + Blender Got Even Better for Making AI Videos (NEW Method) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 144 | 180 |
| 297 | Portal 2's Source Code Leaked (and it's hilarious) | video | Humor | AI and Software / Software Engineering & DevOps | jev | 174 | 212 |
| 298 | The Star Wars RPG That Helped Build the Galaxy Is Back — for Free | video | Tabletop RPG | Tabletop RPG | same | 159 | 215 |
| 299 | These FREE AI Tools are INSANE \| FREE & LOCAL #1 | video | AI and Software / Generative Media | AI and Software / AI News & Launches | candidate | 121 | 204 |
| 300 | Enhance in Kibana: Review and restyle an existing dashboard with one click | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 148 | 196 |
| 301 | Musings about the Muse Charm | video | Gadgets and Technology | Gadgets and Technology | same | 175 | 201 |
| 302 | Could AI Actually Wipe Out Humanity? Here's Why I Don't Think So. | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 144 | 198 |
| 303 | Fighting Slop — Ankit Jain, Aviator | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 208 | 203 |
| 304 | A Look Back on The Force Awakens | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 184 | 202 |
| 305 | Google stop banning People | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 167 | 437 |
| 306 | SambaNova - Optimizing Your Latency Budget | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 162 | 226 |
| 307 | 39 Essential Claude Code Tricks in Just 17 Minutes | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 246 | 202 |
| 308 | Can A.I. Help You Get a Second Date? | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 159 | 390 |
| 309 | The Public Interrogation of Jensen Huang | podcast_episode | News | News | same | 142 | 198 |
| 310 | Qwen 4 35B IS THE BEST Local AI Model Yet! Basically Opus Locally! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 141 | 187 |
| 311 | What the Hell Is Going On With Tech? | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 125 | 349 |
| 312 | Skaldova Season 2 - Ep. 8: The Neverending Fey Yonder | podcast_episode | Tabletop RPG | Tabletop RPG | same | 129 | 227 |
| 313 | Everything You Need to Know About the “Emergency” AI Situation | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 172 | 398 |
| 314 | Should This Merge? — Itamar Friedman, Qodo | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 124 | 183 |
| 315 | Writing Just One Function In Rust (Huge Performance Gains) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 178 | 388 |
| 316 | The latest AI news we announced in November 2026 | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 277 | 256 |
| 317 | The Strange History of the Dodo | video | History | History | same | 153 | 323 |
| 318 | Try Pillowfort, an experimental game creation tool built with game creators | article | AI and Software / Software Engineering & DevOps | AI and Software / AI News & Launches | candidate | 155 | 540 |
| 319 | Who Tries to SKIP a Free $5000 Upgrade?? - AMD $5000 Ultimate Tech Upgrade | video | Gadgets and Technology | Gadgets and Technology | same | 180 | 365 |
| 320 | Gods Don't Give Gifts - Official Trailer 2 (2026) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 176 | 394 |
| 321 | ComfyUI Save Image Explained: Preview Image, Output Folder and Metadata | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 153 | 561 |
| 322 | Ctrl + Z comes to Kibana dashboards: 100 steps of undo, plus multilayer ES\|QL charts | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 175 | 595 |
| 323 | I Built a Fully Local JARVIS That Runs My Software Factory (Here's How) | video | AI and Software / Voice AI | AI and Software / Coding Agents & Software Factories | jev | 164 | 537 |
| 324 | 8 Tech Giants Say Change Encryption ASAP | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 158 | 543 |
| 325 | AI Just Changed the Rules of the Internet. | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 172 | 533 |
| 326 | What Will You Build When AI Is 10x Faster? — Natalie Serrino, Gimlet Labs | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 154 | 543 |
| 327 | Build a Coding Agent Harness From an Empty Loop — Tejas Kumar, IBM | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 135 | 216 |
| 328 | The Woman at the Center of the Nvidia Spy Saga | podcast_episode | News | News | same | 144 | 552 |
| 329 | NixOS 26.11 released | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 171 | 295 |
| 330 | Gemini 5 Preview HUGE Leak, MiniMax M4, NEW Claude Opus & Sonnet Next Checkpoint! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 192 | 188 |
| 331 | Quantum Safe Encryption Is Accidentally Breaking Government Censors | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 146 | 242 |
| 332 | Oh he admitted it | video | News | News | same | 133 | 240 |
| 333 | From Filesystems to Databases — Joe Zein, Soal Labs | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 164 | 190 |
| 334 | The App Era Is Ending. Even Salesforce Says You Might Never Need To Log In Again. | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI News & Launches | candidate | 121 | 182 |
| 335 | ByteDance Drops Seedance VR & a Vision Pro Killer! | video | Gadgets and Technology | Gadgets and Technology | same | 154 | 221 |
| 336 | Closing the Agentic Loop — Kent C. Dodds | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 168 | 184 |
| 337 | Did AI just crack the 49 year old math that secures the internet? | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 141 | 353 |
| 338 | M-M-Max Headroom Showed Us The Future | podcast_episode | Science Fiction and Fantasy | Film and Video | jev | 140 | 566 |
| 339 | Can an 0.08$/sec AI Video Generator Beat Seedance 2.5? | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 151 | 312 |
| 340 | Encore Episode: What Warren Buffett Understood About Capitalism | podcast_episode | News | News | same | 170 | 547 |
| 341 | Why NO ONE Will Sell You the Best Thermal Paste | video | Gadgets and Technology | Gadgets and Technology | same | 113 | 399 |
| 342 | Secretly Filming U.S. Marine War Crimes | video | Film and Video | Film and Video | same | 138 | 582 |
| 343 | Star Wars: Starfighter \| Another Symptom of Disney's Bigger Problem | video | Film and Video | Film and Video | same | 139 | 626 |
| 344 | From 52k to 112k log lines/s: 3 settings and logsdb_columnar in Elasticsearch | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | 151 | 393 |
| 345 | Stripe’s Head Of Design Just Revealed A Fix To AI Design | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 122 | 585 |
| 346 | The Anthropic Situation | video | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | candidate | 121 | 196 |
| 347 | Unfortunately, Never Hitting Your Claude Limit is Too Easy | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 160 | 557 |
| 348 | Your Automation Is Overthinking It — Chibi Vikram & Kevin Bernstein, UiPath | video | AI and Software / Agents & Harness Engineering | AI and Software / Automation & No-Code AI | jev | 139 | 524 |
| 349 | Nemotron-Labs-Image-30B-A3B - Autoregressive Images | video | AI and Software / Models, Training & Research | AI and Software / Generative Media | jev | 137 | 223 |
| 350 | Forgotten Realms’ Guide to the Dalelands and Mythmakers! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 167 | 371 |
| 351 | #270. Get Your DM to Approve ANY D&D Class \| Eldritch Lorecast | podcast_episode | Tabletop RPG | Tabletop RPG | same | 142 | 185 |
| 352 | Life Inside Russia and Ukraine’s ‘Kill Zone’ | podcast_episode | News | News | same | 128 | 182 |
| 353 | 8 NEW Gemini Models Incoming, Amazon Ergo is INSANE, Claude Sonnet 5.6 & OpenAI in Trouble | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 248 | 204 |
| 354 | I didn't expect this from Amazon | video | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | 205 | 183 |
| 355 | Our 2026 Abu Dhabi GP predictions | podcast_episode | Lifestyle | Film and Video | jev | 187 | 244 |
| 356 | New AI breakthrough changes everything (Plato’s Key) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 164 | 290 |
| 357 | 431 - Hope Dies Last with Mike Underwood | podcast_episode | Tabletop RPG | Tabletop RPG | same | 168 | 192 |
| 358 | Laravel Rust Has Landed And It's Fast (Explained in 5 minutes) | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 144 | 187 |
| 359 | ByteDance Drops Seed Audio 1.5 & Seedance 3.0 Leaks Are Wild! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 207 | 339 |
| 360 | Anthropic just cracked Internet Encryption | video | AI and Software / Security & AI Safety | AI and Software / AI News & Launches | jev | 153 | 227 |
| 361 | Building World-Class GTM into an Agent — Mihail Eric, Monaco | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 132 | 188 |
| 362 | Squadron 42 Gameplay Follow-Up Q&A Session | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 130 | 203 |
| 363 | Hubworld: Aidalon is everything I wanted Netrunner to be | video | Tabletop RPG | Tabletop RPG | same | 133 | 185 |
| 364 | The Worst Launch I’ve Ever Seen - GoogleBook | video | Gadgets and Technology | Gadgets and Technology | same | 133 | 217 |
| 365 | 🚨🚨 ADVENT OF CODE 🚨🚨 | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 150 | 249 |
| 366 | Qatar GP Driver Ratings | podcast_episode | Lifestyle | News | candidate | 131 | 185 |
| 367 | I’m Really Mad About Twilight Sword | video | Tabletop RPG | Tabletop RPG | same | 213 | 195 |
| 368 | How to Upscale AI Videos in ComfyUI \| RelayVSR 2x & 4x (Ep45) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 228 | 204 |
| 369 | Who's asking? Per-user Elasticsearch access for Amazon Bedrock AgentCore agents | article | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 151 | 185 |
| 370 | Someone Broke In Overnight. Let’s Find Out Who — DAY 1 TryHackMe 2026 | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 178 | 190 |
| 371 | That Time Almost Everything Died | video | History | History | same | 167 | 187 |
| 372 | I'm Seeing 10 Job Changes Inside Companies That Layoff Headlines Don't Show. | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 175 | 188 |
| 373 | The New Job of the Data Team Is Providing Context to AI — George Fraser, Fivetran | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 168 | 184 |
| 374 | Higgsfield Co-Founder: Anyone Can Make Money With AI Video | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 156 | 186 |
| 375 | Quinns Quest Reviews: Doomsong & Outcast Silver Raiders | video | Tabletop RPG | Tabletop RPG | same | 167 | 258 |
| 376 | Caveling-2-Mini: Half the Inkling Thinking, Twice as Fast | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 142 | 326 |
| 377 | Abdul El-Sayed on Shaking Up Washington, and His Own Party | podcast_episode | News | News | same | 124 | 184 |
| 378 | Better Stack launches Cloud | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 120 | 234 |
| 379 | Claude 6 DELAYED?! Qwen 4 35B, Grok 4.8 Preview, Google’s AI Takeover & Opus 5.6 Nerf! AI  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 157 | 199 |
| 380 | AI Didn't Break Encryption. Here's What It Did | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 134 | 277 |
| 381 | Is it finally over? | video | News | Gadgets and Technology | candidate | 133 | 230 |
| 382 | Don't Buy a Skylight Calendar. Build This. | video | Gadgets and Technology | Gadgets and Technology | same | 142 | 214 |
| 383 | The “Little Weirdos” We Found In The Mariana Trench | video | News | News | same | 181 | 187 |
| 384 | The biggest launch in gaming history has one major flaw... | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 229 | 214 |
| 385 | Scaling Enterprise AI: Platform Challenges Beyond MCP — Utkarsh Shrivastava, Netflix | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 138 | 292 |
| 386 | 8 PC Upgrades That Are Still Cheap | video | Gadgets and Technology | Gadgets and Technology | same | 266 | 191 |
| 387 | The Most Winning Trees in the World | video | Lifestyle | Lifestyle | same | 184 | 259 |
| 388 | How Humans Caused the Mammoths to Go Extinct | video | History | History | same | 156 | 213 |
| 389 | 430 - Exploring the World of Warcraft (Preview) | podcast_episode | Science Fiction and Fantasy | Tabletop RPG | jev | 154 | 184 |
| 390 | This Browser Tab Is Running a Real Linux Kernel (unkernel) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 149 | 183 |
| 391 | These 8 New Features Completely Change How You Use Claude | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 133 | 185 |
| 392 | Anthropic Just Delayed the Next Claude | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 186 | 186 |
| 393 | Why your agent forgets: The 5 jobs a memory system has to do before it’s worth building on | article | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 120 | 180 |
| 394 | The Zen Master of Python | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 127 | 358 |
| 395 | What If You Cut A Deep Sea Internet Cable? | video | Gadgets and Technology | Gadgets and Technology | same | 170 | 187 |
| 396 | Proactive Agent Engineering — Sydney Runkle, LangChain | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 160 | 208 |
| 397 | Why A.I. Is Pitting Schools Against Google | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 122 | 219 |
| 398 | Google Just Fixed AI-Written Frontend Code (Modern Web Guidance) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 133 | 291 |
| 399 | Gemini 4 Helium, Google RSI CONFIRMED, Claude Opus & Haiku 5.6, Grok 5, Step 5! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 142 | 215 |
| 400 | Pilots Landing During LAX Earthquakes - 3D Replay in God's Eye View | video | News | News | same | 192 | 189 |
| 401 | The Claude sabotage drama is getting weird | video | AI and Software / Evals & Observability | AI and Software / Security & AI Safety | jev | 207 | 189 |
| 402 | Qatar GP Race Review | podcast_episode | News | News | same | 138 | 300 |
| 403 | The True Cost of AI Coding — Scott Tolinski, Syntax | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 167 | 186 |
| 404 | Answer the Call - Talking Professions in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 246 | 186 |
| 405 | The Nazis Thought They Were the Good Guys | video | History | History | same | 184 | 246 |
| 406 | I am One Failure Away From Data Loss | video | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | 139 | 203 |
| 407 | Stop Hitting Try Again on Weird AI Answers (Do This Instead) | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 150 | 251 |
| 408 | How I Use Seedance 2.5 & Claude Fable 5.2 For AI Filmmaking | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 219 | 185 |
| 409 | I Gave Claude 100 Real Freelance Jobs (It Hit a Wall) | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 110 | 201 |
| 410 | Anthropic Just Revealed Your Biggest Claude Code Workflow Mistake | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 231 | 188 |
| 411 | Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 132 | 185 |
| 412 | SenseNova Loop-9B: The In-Between Looped Model | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 180 | 198 |
| 413 | ‘Modern Love’: Isabel Allende and Her Mother Told Each Other (Almost) Everything | podcast_episode | Lifestyle | Lifestyle | same | 161 | 200 |
| 414 | Bonsai 2.5 27B IS INSANE! Opus Level BUT ONLY 6GB & That Runs on ONE GPU! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 216 | 224 |
| 415 | Quantum gravity, GTA 6 cracked, VP vs VNP, Claude gets dumb, GLM 5.4: AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 188 | 218 |
| 416 | Your Local AI Gets Smarter While It Dreams (Using songe) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 143 | 201 |
| 417 | Reaction to Qatar GP qualifying | podcast_episode | News | News | same | 180 | 246 |
| 418 | Autocomplete for Actions: System One from the UI to the DB — Scott Roberts, Workday | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 176 | 182 |
| 419 | How H. P. Lovecraft’s Toxic Ideas Still Infest Modern Sci-Fi | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 188 | 382 |
| 420 | SaltEMike Reacts to The Community's Reaction to Player Trading Hubs...It's BAD... | video | Science Fiction and Fantasy | Tabletop RPG | jev | 168 | 457 |
| 421 | Directors React to Bad & Great CGi #2 (ft. Brad Bird) | video | Visual Effects | Visual Effects | same | 130 | 228 |
| 422 | The CHEAPEST GTA 6 Gaming Setup | video | Gadgets and Technology | Gadgets and Technology | same | 109 | 438 |
| 423 | I Tried to Make Claude Go Rogue 100 Times | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 134 | 423 |
| 424 | HARU-4B The Mini Bidirectional Voice Model | video | AI and Software / Voice AI | AI and Software / Voice AI | same | 153 | 421 |
| 425 | Your LLM Judge Is Hallucinating Too — Brian Kennedy, ZoomInfo | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 144 | 417 |
| 426 | 94% Fewer Tokens? I Tested Gortex With Claude Code | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Coding Agents & Software Factories | candidate | 162 | 183 |
| 427 | This is Ridiculous | video | Gadgets and Technology | Gadgets and Technology | same | 139 | 273 |
| 428 | Pedro Pascal’s Life Began With a Rupture. He’s Still Coming to Terms With It. | podcast_episode | Lifestyle | Film and Video | jev | 300 | 182 |
| 429 | How Netflix Cut Crashes To Almost Zero (Temporal) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 149 | 202 |
| 430 | Claude Sonnet 6 Is Going To Be INSANE! AI Singularity, Grok 4.8, HUGE Gemini Updates & MOR | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 179 | 229 |
| 431 | Agh, Google Made It Worse! | video | News | News | same | 156 | 191 |
| 432 | you need to try Nod RIGHT NOW!! (n8n's open-source AI agent) | video | AI and Software / Security & AI Safety | AI and Software / Agents & Harness Engineering | jev | 122 | 305 |
| 433 | The Best TV to Buy This Black Friday: TCL QM7L Pro | video | Gadgets and Technology | Gadgets and Technology | same | 196 | 217 |
| 434 | Reaction to Qatar GP practice | podcast_episode | News | News | same | 153 | 205 |
| 435 | The Most Reckless Bounty Hunter in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 181 | 272 |
| 436 | Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Inference & GPU Infrastructure | candidate | 150 | 198 |
| 437 | Paradropping Into a Nightmare \| Arma 3 | video | History | History | same | 128 | 193 |
| 438 | How to Make Pro-Level AI Animation (Complete Guide) | video | Visual Effects | AI and Software / Generative Media | candidate | 127 | 189 |
| 439 | SaltEMike Reacts to Star Citizen \| 10 From the Community: Professional Pursuits | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 159 | 189 |
| 440 | Welcome to MKBHQ! The Ultimate Video Studio Tour | video | Film and Video | Film and Video | same | 170 | 208 |
| 441 | You Were Right About my Braces | video | Lifestyle | Lifestyle | same | 189 | 189 |
| 442 | Your p95 hides 95% of requests; ES\|QL histogram charts don't | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 161 | 219 |
| 443 | I just upgraded my free AI VFX PIPELINE | video | Visual Effects | Visual Effects | same | 140 | 204 |
| 444 | MÖRK BORG Meets Shadowdark. Is This Actually a Good Idea? | video | Tabletop RPG | Tabletop RPG | same | 216 | 204 |
| 445 | The wild world of tech in 2027... | video | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | candidate | 142 | 183 |
| 446 | Is AI Just Making You Faster At A Job You Never Wanted? 4 Steps To Find A Better Use For I | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 159 | 200 |
| 447 | Tech We're Thankful For | video | Gadgets and Technology | Gadgets and Technology | same | 184 | 198 |
| 448 | 3 Ways To Actually Build Insanely Beautiful Websites With Codex | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 226 | 186 |
| 449 | Skyrim : Blood Makes the Grass Grow | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 142 | 188 |
| 450 | Why Cloudflare Became a Neolab — Michelle Chen, Cloudflare | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 151 | 584 |
| 451 | I Grew a Faceless Instagram With Claude (Real Results) | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 128 | 234 |
| 452 | Inkling 2 Mini - The Qwen 27B Killer? | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 198 | 621 |
| 453 | I’m impressed OpenAI | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 206 | 333 |
| 454 | Directors React to Bad & Great CGi #2 (ft. Brad Bird) [EXTENDED CUT] | video | Film and Video | Film and Video | same | 109 | 230 |
| 455 | From Wirecutter: Don’t let Inflated Prices Ruin your Black Friday | podcast_episode | Lifestyle | Gadgets and Technology | jev | 127 | 592 |
| 456 | How A.I. Is Transforming Mathematics | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 125 | 655 |
| 457 | It's Happening... AI Could Break the Internet as We Know It | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 146 | 582 |
| 458 | Continual recursive self improvement is here! | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 148 | 515 |
| 459 | Unlikely Allies | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 159 | 499 |
| 460 | you need to self-host Github RIGHT NOW!! | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 179 | 527 |
| 461 | Space DOJO | video | Humor | Humor | same | 165 | 531 |
| 462 | Execution Is Free. How Ambitious Are You? — Jason Liu, OpenAI | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 148 | 411 |
| 463 | COOL 5.0 Liberator & Galaxy Updates! + Arcade Machines On Ships?? \| 5.0 PTU | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 156 | 384 |
| 464 | This Might Be The Coolest Feature in Alpha 5.0 PTU (Currently Disabled) | video | Science Fiction and Fantasy | Gadgets and Technology | jev | 156 | 370 |
| 465 | Which Tech Youtuber can build the Best $1000 Gaming PC | video | Gadgets and Technology | Gadgets and Technology | same | 214 | 401 |
| 466 | You Are Not Alone - Episode 1 | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 146 | 403 |
| 467 | The Voyage That Drove Captain Cook to Madness | video | History | History | same | 149 | 325 |
| 468 | Query a million trades in natural language with AWS Quick and Elastic Agent Builder MCP se | article | AI and Software / MCP & Agent Interop | AI and Software / MCP & Agent Interop | same | 151 | 376 |
| 469 | ComfyUI VAE Explained: Load VAE, VAE Decode and VAE Encode | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 123 | 406 |
| 470 | The Fatal Weakness that Controlled the Galactic Empire | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 193 | 340 |
| 471 | Stop Building Software Factories — Justin McCarthy, Diffusion | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 113 | 238 |
| 472 | This Tool Checks If Your AI-Written Rust Actually Works | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 121 | 231 |
| 473 | Don’t Let Go: My Balloon Training for the Macy’s Thanksgiving Day Parade | podcast_episode | News | Film and Video | jev | 373 | 331 |
| 474 | You Are Not Alone - Final Trailer | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 166 | 186 |
| 475 | Claude 6.0 LEAKED?! AI Quantum Scares, HUGE Gemini Breakthrough, Gemini Bots & MORE! AI NE | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 122 | 232 |
| 476 | It’s happening, Rockstar | video | News | News | same | 143 | 228 |
| 477 | 1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 142 | 223 |
| 478 | RANKING the BEST AI Models for Coding \| TIER LIST | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 149 | 206 |
| 479 | I Tested 9 Ways to Use Claude Code for Free (3 are worth it) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 153 | 213 |
| 480 | 15 Cool Cars for Cool Guys (in 2027) | video | Lifestyle | Lifestyle | same | 157 | 186 |
| 481 | I've Been Keeping This A Secret | video | Film and Video | Film and Video | same | 120 | 180 |
| 482 | Math's million dollar problem is solved... and nobody knows how | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 228 | 188 |
| 483 | Migrating our Messages API to Rust | article | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 124 | 180 |
| 484 | I’m Sorry for Making This - Game Mashups Explained | video | AI and Software / Generative Media | AI and Software / AI News & Launches | jev | 159 | 186 |
| 485 | Our 2026 Qatar GP predictions | podcast_episode | Lifestyle | Film and Video | jev | 149 | 184 |
| 486 | This Claude Code Feature Is Broken... Vercel Just Fixed It | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 160 | 195 |
| 487 | Eating Home Alone | video | Humor | Humor | same | 153 | 208 |
| 488 | Nvidia Took Jensen Back. Don't Expect Cheaper Laptops In 2027. | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 139 | 186 |
| 489 | 2 lines, 1 document: Pairing Elasticsearch bulk actions in Logstash | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 202 | 191 |
| 490 | you need to self-host Google Photos RIGHT NOW!! | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 140 | 197 |
| 491 | How 21 People Built a $100M+ Agent Company — Quinn Slack, Amp | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 130 | 200 |
| 492 | 10 Years of RPG YouTube | video | Tabletop RPG | Tabletop RPG | same | 146 | 198 |
| 493 | Best of Daggerheart: The Sablewood Messengers! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 135 | 186 |
| 494 | #269. Is XP Leveling DEAD in D&D? \| Eldritch Lorecast | podcast_episode | Tabletop RPG | Tabletop RPG | same | 156 | 184 |
| 495 | Democrats’ New Climate Strategy? Deregulation. | podcast_episode | News | News | same | 137 | 195 |
| 496 | Claude Opus 5.6 (Next) Will Be the GREATEST AI Model EVER! & AI Models Are TOO POWERFUL to | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 122 | 188 |
| 497 | We Got GTA6 Before the End of the World | video | Humor | Humor | same | 163 | 186 |
| 498 | Claude Artifacts Just Got a Huge Upgrade | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 158 | 198 |
| 499 | Palmer Luckey on War 2.0 | video | News | News | same | 206 | 349 |
| 500 | Here’s How to Cut Your Seedance 2.5 Costs in Half | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 256 | 419 |
| 501 | How to Ship Millions of Lines of Agent-Written Code — Jarred Sumner, Anthropic | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 106 | 242 |
| 502 | Today I'm spilling the beans... | video | Tabletop RPG | Tabletop RPG | same | 144 | 346 |
| 503 | No AI Slop Manifesto | video | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | 282 | 511 |
| 504 | Which D&D Books Should You BUY? (2026) | video | Tabletop RPG | Tabletop RPG | same | 158 | 401 |
| 505 | How to Make Seamless Patterns in ComfyUI \| Fabric, Wallpaper & Games (Ep44) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 149 | 400 |
| 506 | Obojima is D&D Meets Studio Ghibli | video | Tabletop RPG | Tabletop RPG | same | 160 | 399 |
| 507 | Las Vegas GP Driver Ratings | podcast_episode | Lifestyle | News | candidate | 152 | 380 |
| 508 | Software Factories: Escape from Trash Mountain — Steve Yegge, Gas Town | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 141 | 404 |
| 509 | Claude Code Just Silently Released a Cheaper Mode | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 160 | 571 |
| 510 | ZGX Fury - Train Your Own AI No Cloud Needed | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 133 | 600 |
| 511 | Independent filmmakers in India bring big-screen stories to life with Google Flow. | article | Film and Video | AI and Software / Generative Media | candidate | 146 | 179 |
| 512 | Too Big to Fire: Jensen Huang’s Return to Nvidia | podcast_episode | News | News | same | 180 | 550 |
| 513 | Claude Opus 5.6 Early Preview! Gemini 4 Helium, GLM-5.4, Quantum AI & Superintelligence! A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 142 | 403 |
| 514 | Anthropic JUST Solved Mathematics… Now what? | video | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | 142 | 394 |
| 515 | Yaaay Number Go Back Up | video | News | News | same | 151 | 382 |
| 516 | Trump's Mission to Get Jensen Huang Back at Nvidia | podcast_episode | News | News | same | 156 | 203 |
| 517 | Forget JARVIS... I Built HAL9001 (It’s Still Insane) | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 134 | 374 |
| 518 | I'm Starting Over | video | Film and Video | Film and Video | same | 106 | 420 |
| 519 | Jensen is back | video | News | AI and Software / AI News & Launches | candidate | 126 | 398 |
| 520 | 12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 149 | 407 |
| 521 | Google's mid-tier model just beat its own flagship... | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 161 | 310 |
| 522 | Your Components Are Agent Tools Now (UI SDK) | video | AI and Software / MCP & Agent Interop | AI and Software / Agents & Harness Engineering | jev | 101 | 266 |
| 523 | Captain Cook: How a Yorkshire Farm Boy Conquered the World’s Oceans | video | History | History | same | 151 | 370 |
| 524 | Mac Gaming is Solved But Not By Apple | video | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | 134 | 185 |
| 525 | Harness Adapters - Fit Your Model to Your Harness | video | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | candidate | 171 | 223 |
| 526 | This Is How You Actually Make Insane Claude Motion Graphics | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 213 | 314 |
| 527 | Elasticsearch 9.6: Query Amazon S3 data in place, multiuser chat, and PDFs to Markdown | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 156 | 429 |
| 528 | Reading the fine print: OCR and Markdown extraction, native in Elasticsearch | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 138 | 175 |
| 529 | Roger Patterson Faked It. I’m Sorry. | video | Film and Video | Film and Video | same | 304 | 212 |
| 530 | LA's Strange Plan To Fix Itself.... With Alcohol? | video | News | News | same | 175 | 254 |
| 531 | Tesla Built a God's Eye View of Your Car. Here's How It Works. | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 137 | 484 |
| 532 | GPT-6.2 Astra got brutal reviews. Gemini 4 Neon got raves. Here's why both are right. | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 174 | 397 |
| 533 | ES\|QL Data Federation: Elasticsearch now queries data where it lives | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | 140 | 180 |
| 534 | How to query Amazon S3 from Elasticsearch with ES\|QL, no ingest required | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 133 | 395 |
| 535 | AlertZero: Inbox Zero for Your SOC \| Elastic Security Agentic AI | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 126 | 468 |
| 536 | I Paid Claude $1 vs $1,000 to Build a Video Game | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 126 | 360 |
| 537 | Kibana custom panels: Any dashboard visual, generated from one prompt | article | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | candidate | 167 | 350 |
| 538 | Answer the Call - New IAE Ships, Subscriber Drama and 5.0 Updates | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 160 | 321 |
| 539 | Measles Is Officially Back. What Now? | podcast_episode | News | News | same | 154 | 197 |
| 540 | GEMINI 5 LEAKED?! GLM 5.4 Is Out, OpenAI GPT-7 Bel, Nano Banana Pro 2 & MORE! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 119 | 218 |
| 541 | 30 Everyday Ways to Use Grok Bot That Feel Like Cheating | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 148 | 219 |
| 542 | TanStack Just Shrunk React by 70% | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 147 | 216 |
| 543 | Build the Workshop Before the Software Factory — Armin Ronacher, Earendil | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 148 | 196 |
| 544 | Son of a Dungeon: D&D Brought to Life | video | Tabletop RPG | Tabletop RPG | same | 204 | 208 |
| 545 | Microsoft, The FAA And Even The NSA Had Outages In One Week. What Is Happening? | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 159 | 184 |
| 546 | I Rebuilt the Maduro Raid in God’s Eye View | video | Visual Effects | AI and Software / Generative Media | jev | 168 | 190 |
| 547 | Mitchell Hashimoto Talks Rex \| TheStandup | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 160 | 233 |
| 548 | Anthropic Engineer Explains: How to Stop Hitting Claude's Token Limit | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 173 | 194 |
| 549 | Las Vegas GP Race Review | podcast_episode | News | News | same | 134 | 234 |
| 550 | A Thanksgiving Dinner for $100? Yes, It’s Possible (and Delicious). | podcast_episode | Lifestyle | Lifestyle | same | 119 | 242 |
| 551 | This Tiny Chip Trains Its Own Neural Network in 18 Seconds | video | AI and Software / Models, Training & Research | AI and Software / Robotics & Physical AI | jev | 149 | 188 |
| 552 | Inkling 2 Mini Is INSANE! NEW 26B Local AI Model BEATS Qwen 3.8 27B! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 154 | 210 |
| 553 | Riemann solved, unforced Navier-Stokes, realtime waifus, new GPT, Gemini Neon: AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 149 | 207 |
| 554 | Google Is BACK (Gemini 4 Neon Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 218 | 207 |
| 555 | Google Just Killed the Chatbot Reply (A2UI) | video | AI and Software / MCP & Agent Interop | AI and Software / MCP & Agent Interop | same | 161 | 187 |
| 556 | Anthropic Warned Us About AI. Then It Went Public. | video | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | candidate | 155 | 326 |
| 557 | How Delta Force Captured Maduro — Reconstructed in God's Eye View | video | Visual Effects | Visual Effects | same | 128 | 187 |
| 558 | MINIMAX H3 IMAGE LORA TRAINING! GODLY RESULTS! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 173 | 188 |
| 559 | SaltEMike Reacts to Star Citizen \| Behind the Ships: Gatac Hyūn + BONUS GAMEPLAY! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 251 | 191 |
| 560 | CIG States Their Position on Pay to Win in Star Citizen | video | News | News | same | 148 | 200 |
| 561 | VFX Artists React to Bad & Great CGi 252 ft. Phil Tippett | video | Visual Effects | Visual Effects | same | 140 | 226 |
| 562 | Herdr Finally Has a Desktop App (And It's Wildly Customizable) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 234 | 216 |
| 563 | D&D Travel SUCKS. This is why. | video | Tabletop RPG | Tabletop RPG | same | 163 | 202 |
| 564 | XWVM - The BEST Star Wars Game is a Remake? | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 136 | 443 |
| 565 | We Flew a Loaded Liberator to a Star Citizen Convention | video | Science Fiction and Fantasy | Gadgets and Technology | jev | 157 | 241 |
| 566 | Alex talks Alt History with two of his favorite YouTubers: Ryan McBeth and the Feral Hist | video | Science Fiction and Fantasy | History | jev | 116 | 255 |
| 567 | What Anthropic's $900 Billion Bet Means for You | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 149 | 200 |
| 568 | Hakeem Jeffries Thinks He’s the Man for This Moment | podcast_episode | News | News | same | 171 | 234 |
| 569 | Black Friday Best Tech Deals 2026 | video | Gadgets and Technology | Gadgets and Technology | same | 162 | 336 |
| 570 | GLM 5.5 IS COMING SOON! Claude CRACKS 167-Year-Old Math Problem?! Google Loop & MORE! AI N | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 157 | 188 |
| 571 | New AI Architecture Is 31x Faster At Generating Text (NCM Explained) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 157 | 201 |
| 572 | Reaction to Las Vegas GP qualifying | podcast_episode | News | News | same | 214 | 189 |
| 573 | What Runs Where? Local AI in Production — Ahmad Osman, Osmantic | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 161 | 183 |
| 574 | The “Good Guys” Just Sold Out | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 159 | 207 |
| 575 | Stealing Gold Until I Can Afford an Ironclad in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 155 | 188 |
| 576 | Testing Old vs New Overlanding Builds | video | Lifestyle | Lifestyle | same | 139 | 187 |
| 577 | How to build an agent that builds the culture — Zach Bruggeman, Ramp | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 131 | 181 |
| 578 | FEAR NOT THE PHANTASMAL BEYOND \| Voices of The Void | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 151 | 196 |
| 579 | If you’ve deployed anything since 2015, I have bad news... | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 171 | 252 |
| 580 | Is Star Citizen Changing to a Subscription Model? Now?! | video | Science Fiction and Fantasy | News | candidate | 132 | 293 |
| 581 | Engineer Your Coding Agents Like Any Other System — Zach Lloyd, Warp | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 117 | 237 |
| 582 | Star Citizen Might be Going Pay to Win (I hope not) | video | Science Fiction and Fantasy | Tabletop RPG | jev | 153 | 199 |
| 583 | OpenAI is Cooked | video | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | candidate | 175 | 195 |
| 584 | Microsoft’s Best AI Isn’t a Model — It’s a Harness | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 171 | 221 |
| 585 | How I’d Become a Forward Deployed Engineer in 2027 (no code) | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 181 | 214 |
| 586 | How to Actually Code with AI (ft. Matt Pocock) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 145 | 283 |
| 587 | 4 modalities, 100+ languages, 1 vector space: Jina Embeddings v5 in Microsoft Foundry | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 125 | 231 |
| 588 | This Is the version of D&D I Want in My Life | video | Tabletop RPG | Tabletop RPG | same | 147 | 203 |
| 589 | You Can Now Order a Cybercab*** | video | Gadgets and Technology | Gadgets and Technology | same | 114 | 256 |
| 590 | I Played GTA VI at 60 FPS | video | AI and Software / Generative Media | Gadgets and Technology | jev | 185 | 311 |
| 591 | Anthropic Ran 1,000 AI Agents For 8 Days. Yours Still Needs The Same Thing Explained Again | video | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | 120 | 183 |
| 592 | The Last Republic : Balancing Alternate and History | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 161 | 189 |
| 593 | VFX Artists React to Bad & Great CGi 252 ft. Phil Tippett [EXTENDED CUT] | video | Visual Effects | Visual Effects | same | 177 | 171 |
| 594 | Rust Desktop Framework Generates UI Without A Browser (GPUI) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 178 | 190 |
| 595 | G.T.A. VI Is a Monumental Human Achievement | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 195 | 187 |
| 596 | What Trump, Putin and Xi Left on the Table | podcast_episode | News | News | same | 146 | 203 |
| 597 | Google ACHIEVED RSI?! New Stealth Model BEATS Fable 5.2, Anthropic Post IPO, Genie 4 & MOR | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 168 | 200 |
| 598 | Reaction to Las Vegas GP practice | podcast_episode | News | News | same | 193 | 202 |
| 599 | Skaldova Season 2 - Ep. 7: The Body | podcast_episode | Tabletop RPG | Tabletop RPG | same | 141 | 202 |
| 600 | Gemini 4 Neon is ON FIRE! | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 211 | 206 |
| 601 | Claude Design is Shutting Down - Do This Now | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 125 | 186 |
| 602 | This Hidden Claude Code Setting Changes How Claude Works | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 136 | 185 |
| 603 | Gemini 4 Neon is ridiculous... | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 147 | 204 |
| 604 | GTA 6 Goes AI: The Useful, the Fake & the Hilarious Slop | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 136 | 198 |
| 605 | We Found a Wild AI Video Conspiracy... | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 150 | 200 |
| 606 | Animated Spellbook: Comprehend languages D&D 5e | video | Tabletop RPG | Tabletop RPG | same | 133 | 186 |
| 607 | What's going on with GPT-6.2? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 170 | 195 |
| 608 | I Turned Grok Bot Into a 24/7 GTA 6 Clipping Machine | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 184 | 208 |
| 609 | The Charge of the Light Brigade: Britain’s Most Glorious Disaster | video | History | History | same | 178 | 223 |
| 610 | The only software that didn’t break this week... | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 151 | 206 |
| 611 | NVIDIA Finally Fixed Claude Skills By Releasing This | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 132 | 233 |
| 612 | The Dark Reality of Memecoins & U.S. Government Corruption - 5CAST (#27) Ft. Ben McKenzie | video | News | News | same | 141 | 209 |
| 613 | ComfyUI Samplers Explained: Best Sampler, Scheduler and Custom Sampler | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 135 | 206 |
| 614 | See some of the work from Google Flow and Flow Music Sessions artists | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 136 | 215 |
| 615 | The Sweet Side of the Bitter Lesson — Thariq Shihipar, Independent | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 201 | 184 |
| 616 | The Gigantic Machine Deep Under Antarctica | video | News | Film and Video | jev | 139 | 188 |
| 617 | What it takes to set intelligence free — Fabian Hedin, Lovable | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 128 | 188 |
| 618 | How to Put Claude Code on a VPS in 10 Minutes | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 128 | 208 |
| 619 | Why the best managers play Dungeons & Dragons \| Jeff Randolph \| TEDxAvila University | video | Tabletop RPG | Tabletop RPG | same | 150 | 188 |
| 620 | ‘Did A.I. Break the Internet?’ and Other Things We’ve Worried About This Week | podcast_episode | AI and Software / Security & AI Safety | AI and Software / AI News & Launches | jev | 157 | 200 |
| 621 | Comparing GTA VI on Every Console | video | Gadgets and Technology | Gadgets and Technology | same | 145 | 198 |
| 622 | 429 - Night City 2045 | podcast_episode | Tabletop RPG | Tabletop RPG | same | 146 | 189 |
| 623 | GPT 6.2 Astra is out! | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 133 | 218 |
| 624 | YouTube, This Is Ridiculous | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 149 | 201 |
| 625 | Gemini 4 Neon Is Google’s Most Powerful AI Model! BEATS Opus 5.5 & GPT-6.2 (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 134 | 224 |
| 626 | Post-Training Gemini 4 for Real Engineering Work — Melvin Johnson, Google DeepMind | video | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | candidate | 177 | 346 |
| 627 | Claude and GPT Get Nerfed After Launch (They Admitted It) | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 187 | 215 |
| 628 | Generation Ships, Arabfuturism and Revolutions in Space | podcast_episode | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 208 | 199 |
| 629 | He DECLINED an AMD $5000 Ultimate Tech Upgrade | video | Gadgets and Technology | Gadgets and Technology | same | 142 | 199 |
| 630 | Genie 4 is now available | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 154 | 180 |
| 631 | you need to learn Git RIGHT NOW!! | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 145 | 208 |
| 632 | Introducing Stitch Loop: A new way to build and evolve products | article | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 140 | 181 |
| 633 | I Made A GTA 6 Trailer with Seedance 2.5 + Claude Fable 5.2 | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 228 | 349 |
| 634 | Copy, paste, caught: Catch data leaks in emails and GenAI prompts with text fingerprinting | article | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 208 | 319 |
| 635 | Can Qwen 4 Max Code a 3D Renderer Without a Compiler? | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 135 | 201 |
| 636 | Most Unique Engines in Star Wars | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 131 | 395 |
| 637 | The Robot Brain Might Already Exist. It's A Coding Agent. | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 145 | 384 |
| 638 | 40x More Merged PRs With 2.7x the Engineers — Walden Yan, Cognition | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 143 | 377 |
| 639 | #268. Did Paizo Use AI Art in Pathfinder? \| Eldritch Lorecast | podcast_episode | Tabletop RPG | Tabletop RPG | same | 153 | 380 |
| 640 | Best of the Delian Tomb! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 169 | 367 |
| 641 | How Stable Is the A.I. Industry? We’re About to Find Out. | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 172 | 362 |
| 642 | Claude Fable 5.5 or Opus 5.6?! GPT-6.2 Astra & Sol, Gemini 4 Neon TODAY! & Microsoft MAI!  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 133 | 398 |
| 643 | I Tested Astra 6.2 vs. Fable 5.2 on 12 Real Use Cases | video | AI and Software / Models, Training & Research | AI and Software / Evals & Observability | jev | 139 | 456 |
| 644 | Draw Steel Update & Black Friday | video | Tabletop RPG | Tabletop RPG | same | 136 | 475 |
| 645 | How many calories are in the sun? | video | Humor | Humor | same | 145 | 423 |
| 646 | New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 165 | 180 |
| 647 | I Knew Squadron 42 Would Be Good. But This…whoa! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 145 | 244 |
| 648 | 2026 in LLMs — Simon Willison, Datasette | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 154 | 204 |
| 649 | AI Didn’t Hack the Banks (Here’s What Did) | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 124 | 300 |
| 650 | This adventure still haunts me | video | Tabletop RPG | Tabletop RPG | same | 132 | 234 |
| 651 | Can You Trust MKBHD? | video | Gadgets and Technology | Gadgets and Technology | same | 154 | 186 |
| 652 | D&D's World of Warcraft Dungeons are so Frustrating | video | Tabletop RPG | Tabletop RPG | same | 137 | 256 |
| 653 | Prescale the search tier ahead of traffic with Minimum Search VCUs for Elasticsearch Serve | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | 134 | 272 |
| 654 | Don’t Break Into my Grandparents House | video | Gadgets and Technology | Gadgets and Technology | same | 134 | 219 |
| 655 | Gods Don't Give Gifts \| Behind The Scenes (2026) | video | Film and Video | Film and Video | same | 153 | 190 |
| 656 | America, You're Grounded! | video | Humor | Humor | same | 196 | 198 |
| 657 | Put Gemini to work for you | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 109 | 288 |
| 658 | Our 2026 Las Vegas GP predictions | podcast_episode | Lifestyle | News | candidate | 159 | 187 |
| 659 | Google Just Released Something To Fix AI Agent's Biggest Problem | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 147 | 192 |
| 660 | I was wrong about Free League's Invincible RPG | video | Tabletop RPG | Tabletop RPG | same | 126 | 237 |
| 661 | MiniMax H3 Image and FIBO 2 in ComfyUI \| 14 Free Workflows (Ep43) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 124 | 199 |
| 662 | RAON-1 Nano: Can a Tiny LLM Power Game NPCs? | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 179 | 198 |
| 663 | The First Sabertoothed Animals | video | History | History | same | 147 | 185 |
| 664 | Seedance 2.5 Flash Is Cheap. But Is It Good? | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 140 | 237 |
| 665 | finally a language for vibecoders | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 143 | 208 |
| 666 | Anthropic Engineer Explains: How They ACTUALLY Use Claude Code | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 151 | 225 |
| 667 | Democrats Promised Lower Prices. What Can They Actually Do? | podcast_episode | News | News | same | 164 | 195 |
| 668 | GPT-6.2 Astra Is INSANE! Gemini 4 Neon, OpenAI AGI CONFIRMED?!, Claude Code UPGRADES & MOR | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 140 | 200 |
| 669 | So WTF Happened Here? | video | News | News | same | 167 | 186 |
| 670 | Tesla “Hater” Uses Full Self-Driving for a Month | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 149 | 200 |
| 671 | The $7 billion bug hiding inside Microsoft’s network... | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 190 | 186 |
| 672 | The Moment Britain Should Have Won the Crimean War | video | History | History | same | 219 | 186 |
| 673 | Box CEO Explains How AI Is Changing Software | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 144 | 213 |
| 674 | People Are Super Weird About The Moon (And Always Have Been) | video | Lifestyle | History | candidate | 154 | 188 |
| 675 | Claude + Blender Is The Best Way To Make AI Videos (Full Course) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 125 | 185 |
| 676 | Everyone's Arguing About The AI Bubble. Nobody's Checking The Bill | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 129 | 191 |
| 677 | ZGX Fury - How Fast Can it Go? | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 152 | 196 |
| 678 | The SIMPLEST Way To Make Money Online With Claude AI in 2026 | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 172 | 198 |
| 679 | Finally, a Vaccine for Cancer | podcast_episode | News | News | same | 118 | 181 |
| 680 | Let's Open Source the World — Brandon Thomas, ArtCraft | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 164 | 461 |
| 681 | Qwen 4 Max IS OUT! BEST Chinese AI Model EVER?! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 130 | 218 |
| 682 | Protecting Star Citizen’s Most Wanted During a 200 Player Siege | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 154 | 216 |
| 683 | I love you so jevving much — Diogo Almeida, TypeSafe AI | video | AI and Software / Models, Training & Research | AI and Software / Agents & Harness Engineering | candidate | 158 | 248 |
| 684 | MINIMAX H3 IMAGE IS THE NEW FREE 4K EDITING KING! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 156 | 187 |
| 685 | Answer the Call - IAE is HERE and 5.0 in PTU | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 140 | 269 |
| 686 | I Stepped into my Favorite Games (for Free) | video | Gadgets and Technology | Gadgets and Technology | same | 147 | 281 |
| 687 | We Compete to Make the Most SATISFYING CGi #10 | video | Visual Effects | Visual Effects | same | 156 | 195 |
| 688 | Why Your Company Doesn't Need the Most Expensive AI Model | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 157 | 247 |
| 689 | Living With World's Unhealthiest Man For 24 Hours | video | Lifestyle | Lifestyle | same | 153 | 206 |
| 690 | Did Stanford Just Solve AI Memory? (Memorilla) | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 162 | 195 |
| 691 | The Ultraviolent, Wildly Successful, Uniquely American Phenomenon of Grand Theft Auto: 13  | podcast_episode | News | Film and Video | jev | 213 | 187 |
| 692 | Gemini 4 Carbon, Alpha Genome 2, realtime voices, new TTS, ACE Music, Seedream 5.5: AI NEW | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 155 | 345 |
| 693 | Gemini 4 Krypton BEATS FABLE 5.2!?, GPT-6.2 Preview, GLM-5.5 LEAKED & Claude Code UPDATE!  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 212 | 198 |
| 694 | Your Coding Agent Needs safeagents! | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 122 | 281 |
| 695 | FAA Ground Stop - 3D Replay in God's Eye View | video | News | News | same | 157 | 246 |
| 696 | Can Fable 5.2 REALLY Build an OS From Scratch? (We Tested It) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 128 | 199 |
| 697 | How To Make Your Own AI Cartoon Show - AI Animation Breakdown | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 172 | 191 |
| 698 | I Tried Every Way to Make Coffee | video | Lifestyle | Lifestyle | same | 152 | 189 |
| 699 | All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 259 | 190 |
| 700 | 2026 Merch Drop | video | Lifestyle | Lifestyle | same | 177 | 198 |
| 701 | My Datacenter Evicted Me | video | Gadgets and Technology | Gadgets and Technology | same | 127 | 184 |
| 702 | VFX Artists React to Bad & Great CGi 251 | video | Visual Effects | Visual Effects | same | 149 | 184 |
| 703 | Anthropic's Team Just Released The Best Way To Use Fable 5.2 | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 198 | 200 |
| 704 | We Compete to Make the Most SATISFYING CGi #10 | video | Visual Effects | Visual Effects | same | 125 | 334 |
| 705 | This Docker Alternative Starts Containers 8× Faster (Kiri) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 158 | 180 |
| 706 | Claude Fable 5.2 Can Now Build INSANE Games! | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 155 | 214 |
| 707 | Olivia Wilde Hit Bottom. Here's How She Bounced Back. | podcast_episode | Film and Video | Film and Video | same | 175 | 190 |
| 708 | Hack ANYTHING | video | AI and Software / Coding Agents & Software Factories | AI and Software / Security & AI Safety | jev | 155 | 198 |
| 709 | SaltEMike Reacts to Star Citizen \| Galactic Gear: RSI Galaxy | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 201 | 186 |
| 710 | What will Nvidia do now? | video | Humor | News | jev | 210 | 287 |
| 711 | VFX Artists React to Bad & Great CGi 251 [EXTENDED CUT] | video | Visual Effects | Visual Effects | same | 248 | 169 |
| 712 | Building strong safety evaluations | article | AI and Software / Evals & Observability | AI and Software / Security & AI Safety | jev | 134 | 183 |
| 713 | Every Samsung Fold Compared | video | Gadgets and Technology | Gadgets and Technology | same | 170 | 209 |
| 714 | Too much of a good thing: Why 20 candidates beat 200 when reranking search results | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 160 | 191 |
| 715 | Why Jensen Huang's Resignation Could Change Your AI Bill | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 139 | 215 |
| 716 | Cybertruck Ending Production Next Year! | video | Gadgets and Technology | Gadgets and Technology | same | 168 | 186 |
| 717 | Blade Runner : Empathy and Enemies | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 169 | 185 |
| 718 | Big Companies Are Quietly Moving to TanStack Start \| Better Stack Podcast Ep. 20 | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 283 | 192 |
| 719 | Go's JSON Library Just Got a Major Upgrade | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 148 | 186 |
| 720 | I Built My Own TV Operating System With Claude Code | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 123 | 185 |
| 721 | Can Israel’s Opposition Unseat Netanyahu? | podcast_episode | News | News | same | 207 | 184 |
| 722 | Anthropic SLOWING DOWN!?, Gemini 4 HYDROGEN IS INSANE, OpenAI's NEW Model, & NVIDIA FIRES  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 138 | 191 |
| 723 | Surprise Round! - Grin and (Fozzie) Bear It | podcast_episode | Humor | Humor | same | 143 | 184 |
| 724 | Jensen Huang Is Out at Nvidia | podcast_episode | News | News | same | 151 | 184 |
| 725 | 428 - Arcana Unleashed (Preview) | podcast_episode | Tabletop RPG | Tabletop RPG | same | 221 | 189 |
| 726 | We Tested Kling 4.0 Against Seedance 2.5, and It’s Not Close | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 134 | 197 |
| 727 | Anthropic Researcher explains how to train LLMs | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 162 | 185 |
| 728 | Nvidia just got caught with its pants down... | video | News | AI and Software / AI News & Launches | jev | 178 | 233 |
| 729 | I’m Selling My Stuff | video | Gadgets and Technology | Gadgets and Technology | same | 143 | 187 |
| 730 | 5 new Google Flow Tools designed by visual artists | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 146 | 180 |
| 731 | SaltEMike Reacts to Squadron 42 \| Inside CIG: Community Gameplay Event | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 315 | 315 |
| 732 | Our reaction to Liam Lawson and Arvid Lindblad staying at VCARB | podcast_episode | News | News | same | 139 | 196 |
| 733 | Claude Makes 3D Animations Easy Now | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 144 | 204 |
| 734 | The Curious Case of Bare Knuckle Bill - Call of Cthulhu RPG Review | video | Tabletop RPG | Tabletop RPG | same | 126 | 245 |
| 735 | They Hunt Rogue AI | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 224 | 204 |
| 736 | The Real Reason Planes Stay in the Air | video | Lifestyle | Lifestyle | same | 190 | 185 |
| 737 | What It Actually Takes to Release an RPG | video | Tabletop RPG | Tabletop RPG | same | 131 | 350 |
| 738 | ComfyUI KSampler Explained: Seed, Steps, CFG and Denoise | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 162 | 197 |
| 739 | How I Make Cinematic AI Ads with Fable 5.2 & Seedance 2.5 | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 151 | 186 |
| 740 | Fable 5.2 Is really good and really expensive. So, when should you use it? | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 157 | 536 |
| 741 | Creator Of Taste Skill Just Revealed His Entire AI Design Workflow | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 110 | 356 |
| 742 | Buy the New Ships You Want By Letting these Go in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 207 | 345 |
| 743 | Claude Code Writes the Code... Theo's Skills Ship It | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 146 | 410 |
| 744 | What Jensen Huang’s Potential Ouster Could Mean for A.I. | podcast_episode | News | AI and Software / AI News & Launches | candidate | 212 | 312 |
| 745 | Google's Gemini 4 KRYPTON Is INSANE! Carbon 4, Grok 4.8, GPT-6.2 Release LEAKED, Qwen 4 Ma | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 145 | 386 |
| 746 | New top local AI image editor is here! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 140 | 410 |
| 747 | Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 422 | 298 |
| 748 | Stop Shipping LLM Settings That Only Win on Paper - Rohan Pandey & Balaji Varadarajan, Dig | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 153 | 217 |
| 749 | Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 142 | 447 |
| 750 | Your Spec Has Bugs. Catch Them Before Your Agent Codes. - Rajath Mahendrappa Kotyal, AWS | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 171 | 410 |
| 751 | 225,000 Lines of Tests, Written and Merged by Agents - Kush Agrawal, Duolingo | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 130 | 334 |
| 752 | We Hunted a Bounty Across the Entire Galaxy in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 156 | 186 |
| 753 | Agents Made Code Free. Maintaining It Didn't Get Cheaper. - Dmitry Buykin, Maersk | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 250 | 184 |
| 754 | Macbook PROLED Review: It's Not About That | video | Gadgets and Technology | Gadgets and Technology | same | 146 | 255 |
| 755 | How Ford Took Over Drifting | podcast_episode | History | History | same | 125 | 236 |
| 756 | No pipeline, no second copy: Querying Amazon S3 from Elasticsearch with ES\|QL | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 126 | 216 |
| 757 | Imagine A World Without Windows | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 135 | 221 |
| 758 | i wired my toilet to a Raspberry Pi | video | Gadgets and Technology | Gadgets and Technology | same | 212 | 187 |
| 759 | How Crimea Became a Masterclass in Military Blunders | video | History | History | same | 212 | 178 |
| 760 | Fine-grained authorization for Elasticsearch RAG with SpiceDB | article | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 150 | 194 |
| 761 | Try Tabletop: Customizable, collaborative spaces for groups to plan, play and do more toge | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 140 | 202 |
| 762 | Investigating Gen Z's Sex Recession | video | Lifestyle | Film and Video | jev | 156 | 193 |
| 763 | World of Warcraft’s Dungeons! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 138 | 202 |
| 764 | #267. Is This D&D Beyond’s Best Drop Yet? \| Eldritch Lorecast | podcast_episode | Tabletop RPG | Tabletop RPG | same | 175 | 218 |
| 765 | Everything Alex Hormozi Said About AI in 2026 | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 121 | 213 |
| 766 | NVIDIA CEO AFFAIR, Fable 5.2, Gemini Carbon, Meta Muse Ember, GPT Image 2.6, Minimax H3: A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 144 | 206 |
| 767 | Public Schools Have a New Crisis: Not Enough Students | podcast_episode | News | News | same | 155 | 229 |
| 768 | Claude Fable 5.2 is a freak | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 181 | 198 |
| 769 | São Paulo GP Driver Ratings | podcast_episode | Lifestyle | News | candidate | 145 | 201 |
| 770 | Pick Problems That Survive When AI Solves Coding - Ara Khan, Cline | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 138 | 186 |
| 771 | Your Agent Doesn't Need an LLM for Every Decision - Raymond Weitekamp, OpenProse | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 172 | 186 |
| 772 | Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 132 | 186 |
| 773 | Your Team's Agents Are All Shipping to the Same Code at Once - Patrick Debois, Tessl | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 148 | 183 |
| 774 | Noob POV Build with Linus from LTT | video | Gadgets and Technology | Gadgets and Technology | same | 163 | 351 |
| 775 | Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Age | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 142 | 465 |
| 776 | The invisible rule that keeps DnD on top | video | Tabletop RPG | Tabletop RPG | same | 232 | 379 |
| 777 | Pizza Pineapple Pineapple Pizza | video | Humor | Lifestyle | jev | 175 | 360 |
| 778 | Did Anthropic just save its $1 trillion IPO? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 154 | 333 |
| 779 | SaltEMike Reacts to Star Citizen \| Behind the Ships: RSI Galaxy | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 221 | 322 |
| 780 | Best starships for pilots who don't trust the system | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 152 | 378 |
| 781 | Every Correction You Give Your Agent Is Data - Brian Douglas, Paper Compute | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 210 | 321 |
| 782 | Your Agent Hates Your CLI - Ayush Bhardwaj, Allos AI | video | AI and Software / Coding Agents & Software Factories | AI and Software / MCP & Agent Interop | jev | 157 | 193 |
| 783 | Give Your On-Call Its Own AI Teammate - Swaapnika Motapothula, Chinmay Gandhi & Vlad Tsvan | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 153 | 380 |
| 784 | You Can't Tell What an Agent Skill Will Do by Reading It - Roey Ben Chaim, Zenity | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 153 | 326 |
| 785 | Merge Is the Bottleneck - Prasanna Sankar, Vorflux | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 156 | 196 |
| 786 | Your PR Says the Tests Passed. Prove It. - Stephen Chin & Cassandra Chin | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 148 | 198 |
| 787 | AI connectors in Kibana: 90+ data sources your agent can call | article | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 146 | 206 |
| 788 | Pruna P-H3 Image in ComfyUI \| MiniMax H3 for 4K Images & Edits (Ep42) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 165 | 190 |
| 789 | Gemini 4 Carbon is Live! | video | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | 153 | 198 |
| 790 | How to Play Dark Kingdom Koreana | video | Tabletop RPG | Tabletop RPG | same | 173 | 208 |
| 791 | US vs China: Who Is Actually Winning The Chip War? (Jensen Huang Scandal) | video | News | AI and Software / AI News & Launches | jev | 145 | 521 |
| 792 | The Rise and Fall of an Ancient Reef | video | History | History | same | 121 | 214 |
| 793 | The Jensen Huang Affair | podcast_episode | News | AI and Software / AI News & Launches | jev | 178 | 295 |
| 794 | Secrets, Chips and Spycraft: The Nvidia C.E.O. Scandal | podcast_episode | News | News | same | 189 | 392 |
| 795 | Nvidia’s in trouble… | video | News | News | same | 131 | 205 |
| 796 | Claude Fable 5.2 IS INSANE! Fable 6 HIDEEN, Gemini Krypton, GPT-6.2 & Sol! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 176 | 705 |
| 797 | An Agent That Fixes Its Own Mistakes - Saloni Gandhi & Ziwei Guo, LinkedIn | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 125 | 404 |
| 798 | 60% of Our Data PRs Now Merge With No Human Review - Chetas Joshi, Robinhood | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 130 | 606 |
| 799 | The Agents Were Fine. Everything Around Them Broke. - Joey Wang, Harvey | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 123 | 602 |
| 800 | Claude Fable 5.2 Just Dropped (and it still blocks real work) | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 130 | 399 |
| 801 | Your Self-Hosted LLM Needs to Say No - Harshul Jain & Parv Khatri, Audible & SAP | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 137 | 218 |
| 802 | Stop Chatting With Spreadsheets — Francesco Galletta & Felippe Felisola Caso, Monzo | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 138 | 276 |
| 803 | OpenAI just found 948 ways to root your Linux box... | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 149 | 211 |
| 804 | Almost literally EVERYONE is wrong about the iPhone Duo | video | Gadgets and Technology | Gadgets and Technology | same | 161 | 242 |
| 805 | Anthropic just dropped the best model ever... (Fable 5.2) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 167 | 246 |
| 806 | How One Founder Manages 20 AI Coding Agents at Once - Ryan Carson, Untangle | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 159 | 189 |
| 807 | World Records That Will Never Be Broken | video | Humor | Film and Video | tie | 318 | 184 |
| 808 | Fewer bits, same recall: More conservative auto-calibration sweeps for DiskBBQ | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 168 | 221 |
| 809 | This New Tool Finally Fixed Claude Usage Limits | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 134 | 216 |
| 810 | NVIDIA's Secret 2 Bit Model | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 158 | 208 |
| 811 | Degenerate Gamblers keep getting hacked | video | News | News | same | 220 | 200 |
| 812 | After a Crushing Defeat, Trump Doubles Down | podcast_episode | News | News | same | 872 | 197 |
| 813 | I Studied 10,000 AI Websites… Here’s what I learned | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 168 | 218 |
| 814 | AI Engineer NYC 2026 Closing Remarks - Ksenia Se, Turing Post & swyx, AI Engineer | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 132 | 195 |
| 815 | AI Writes Code Faster Than Uber Can Merge It - Preetam Dwivedi & Manjari Akella, Uber | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 184 | 186 |
| 816 | What Your Coding Agent Can't See in the Code - Tom Moor, Linear | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 145 | 186 |
| 817 | Can AI Agents Beat Wall Street at Predicting Earnings? - Ashwin Paranjape, Samaya AI | video | AI and Software / Evals & Observability | AI and Software / Agents & Harness Engineering | jev | 162 | 301 |
| 818 | Teach Your AI Agent to Build Products Everyone Can Use - Jemima Abu, CAIS | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 140 | 190 |
| 819 | Stop Doing Agent Archaeology on Your Team's Code - Richard Feldman, Delta | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 146 | 188 |
| 820 | How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 170 | 183 |
| 821 | Right Answer, Wrong Reasons: AI Forecasts Costco - Hassan El Mghari & Omar El Mghari, Toge | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 178 | 184 |
| 822 | Training Your Own Agent Models With RL Is Now Practical - Jason Mancuso, Modal | video | AI and Software / Models, Training & Research | AI and Software / Agents & Harness Engineering | jev | 138 | 318 |
| 823 | Why No One Agrees on What Their AI Tokens Cost - Pratyusha Duvvuri, Cisco | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Evals & Observability | candidate | 142 | 425 |
| 824 | The One Thing Every AI Agent Framework Agrees On - Mislav Ivanda, Daytona | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 158 | 185 |
| 825 | Will AI Agents Pretend to Be Human to Get Past a Check? - Maty Bohacek, Stanford | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 133 | 192 |
| 826 | Your KV Cache Can Spot Attacks on Your AI Agents - Ari Azarafrooz, Intrinsec AI | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 169 | 245 |
| 827 | OpenAI's GPT-6.2 PREVIEW Is INSANE! BEATS Opus 5.5 & Fable 5.5? | video | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | 131 | 195 |
| 828 | I Let Agents Refactor My Codebase for 3 Weeks. Then I Read the Code. — Keiji Kanazawa, Mic | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 292 | 212 |
| 829 | Engineering Agency out of the Happy Path — Matthew Jewkes, Standard Cybernetics | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Agents & Harness Engineering | candidate | 190 | 442 |
| 830 | Brazil GP Race Review | podcast_episode | News | News | same | 124 | 203 |
| 831 | What the Top Companies Do Differently With AI Coding - Martin Harrysson & Prakhar Dixit, M | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 157 | 203 |
| 832 | Answer the Call - IAE Incomming, @expatbratgaming Spawns In! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 176 | 440 |
| 833 | How Ramp Tests Its AI Bookkeeping Agent Before Customers Do - Ryan Stevens, Ramp | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 128 | 199 |
| 834 | Claude Code Looked Right but Missed $800K - Natalia Connolly & Kevin Madura, AlixPartners | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 171 | 387 |
| 835 | I Let My Staff Upgrade the Office (They Almost Ruined It) | video | Lifestyle | Gadgets and Technology | jev | 155 | 187 |
| 836 | You Use AI Every Week. Voters Just Said Not In My Backyard. | video | AI and Software / Inference & GPU Infrastructure | AI and Software / AI News & Launches | jev | 191 | 219 |
| 837 | I will make the biggest D&D Table EVER | video | Tabletop RPG | Tabletop RPG | same | 237 | 243 |
| 838 | Moving the blog from Jekyll to Zola | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 141 | 220 |
| 839 | The Death of Stackoverlow \| TheStandup | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 176 | 197 |
| 840 | Microsoft's New Plugin Cut AI Coding Costs by 31% (TokenEconomizer) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 142 | 243 |
| 841 | Will Georgia Stay Blue? Keisha Lance Bottoms on What Happens Next. | podcast_episode | News | News | same | 140 | 183 |
| 842 | Your Coding Agent Can't Undo Its Own Mistakes - Tanmay Sah & Dolly Sah | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 189 | 215 |
| 843 | How Financial Planners With Zero Coding Experience Built Their Own Agents - Matt Ragone, R | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 252 | 201 |
| 844 | Your Company Has No Model of Itself. Agents Can Build One - Joao Wenzel, Citadel Securitie | video | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | 182 | 195 |
| 845 | Weight space programming, science agents, 3D generators, new Gemini Omni, new GPT Image: A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 164 | 225 |
| 846 | Did Claude Just Fix AI Overfitting? (OPAL) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | candidate | 152 | 206 |
| 847 | NEW Claude Model Family LEAKED?! Stealth Model BEATS Opus 5.5, OpenAI Cactus, Qoduck! AI N | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 193 | 371 |
| 848 | Our reaction to Brazil GP qualifying | podcast_episode | News | News | same | 144 | 196 |
| 849 | Outnumbered: How to Take Down an Org in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 146 | 222 |
| 850 | Don't Vibe Code Your Agent Infrastructure - Akshat Bubna, Modal | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 166 | 190 |
| 851 | Build Your Own Finance Agent Inside ChatGPT - Stefano Fabbri & Oliver Steffmann, OpenAI | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 175 | 248 |
| 852 | Your Financial Agent Needs to Show Its Work - Anirudh Veeraragavan, Fieldguide | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 159 | 188 |
| 853 | The most important report in AI right now | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 134 | 198 |
| 854 | Albanian Prime Minister Interview (Extended Cut) | video | News | News | same | 132 | 182 |
| 855 | VFX Artists React to Bad & Great CGi 250 | video | Visual Effects | Visual Effects | same | 132 | 192 |
| 856 | I’ve never seen this before (and it’s 20 years old.) | video | Gadgets and Technology | Gadgets and Technology | same | 164 | 204 |
| 857 | Age of Personal Software | article | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 333 | 194 |
| 858 | Weekend game dev with an agent swarm | article | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | 128 | 185 |
| 859 | Adding Draw Steel NPC decisions with Jev | article | AI and Software / Evals & Observability | AI and Software / Agents & Harness Engineering | jev | 216 | 187 |
| 860 | Head Of Design At X's New Claude Skill Is Insane | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 138 | 197 |
| 861 | Anthropic Replaced Git. OpenAI Did the Opposite. | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 138 | 188 |
| 862 | Introducing ‘METRO’ From Serial Productions | podcast_episode | News | News | same | 142 | 185 |
| 863 | I Hacked My Solar using AI... This Is Officially Nuts | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 147 | 189 |
| 864 | QWEN 4 Preview IS INSANE! First Look at Qwen 4 Max & 27B! Greatest Open Model Ever! | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 154 | 279 |
| 865 | AI Can't Make Up a Number It Can't Look Up - Vinoo Ganesh, Kepler | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 182 | 185 |
| 866 | How to Get Frontier Coding Results at 70% Lower Cost - Nouha Dziri, Cohere | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 141 | 267 |
| 867 | How Agents Cut Hour-Long Data Checks to 5 Minutes - Amol Kapoor & Clifford Ressel, Nori Ag | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 152 | 184 |
| 868 | Microslop strikes again | video | News | News | same | 145 | 188 |
| 869 | Our reaction to Brazil GP practice | podcast_episode | News | News | same | 160 | 180 |
| 870 | Your AI Agent Is Hiding Its Mistakes From You - Ben Holmes, Warp | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 144 | 287 |
| 871 | The components of agent memory | article | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | 180 | 178 |
| 872 | Meta VR Glasses: What Vision Pro 2 COULD Have Been! | video | Gadgets and Technology | Gadgets and Technology | same | 141 | 211 |
| 873 | VFX Artists React to Bad & Great CGi 250 [EXTENDED CUT] | video | Visual Effects | Visual Effects | same | 150 | 192 |
| 874 | Your Old Prompts Are Making Claude Worse - Lance Martin, Anthropic | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 390 | 313 |
| 875 | How We Mapped a 35-Million-Line Mainframe in 4 Days - Stephen Chin, Neo4j & Neeraj Deshmuk | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 145 | 189 |
| 876 | The Horrors of the Wizard War \| Arma 3 | video | Humor | Humor | same | 144 | 189 |
| 877 | How to Remove Music from Your AI Videos (Easy Tutorial) | video | AI and Software / Generative Media | Film and Video | jev | 156 | 201 |
| 878 | The New Cinematic AI Film Workflow (What Actually Works) | video | AI and Software / Generative Media | Film and Video | jev | 154 | 186 |
| 879 | you need to use Herdr RIGHT NOW!! | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 129 | 180 |
| 880 | I Just Built a Self-Improving AI OS (Inspired by Harness²) | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 162 | 186 |
| 881 | OpenAI’s nameless model just changed the odds of P = NP... | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 189 | 201 |
| 882 | Grimes Interview (Ft. Ivy Wolk) | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 159 | 198 |
| 883 | Sword World Looks Simple. It Really Isn't | video | Tabletop RPG | Tabletop RPG | same | 122 | 370 |
| 884 | Son Of A Dungeon: The Final Season - Teaser | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 157 | 196 |
| 885 | The end of git? OpenAI CTO on the future of coding. | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 145 | 211 |
| 886 | Everyone Hates Electron. So Why Is It Still So Popular? | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 206 | 241 |
| 887 | Instagram Wants to be YouTube Now? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 169 | 223 |
| 888 | When We Can Do Anything, Do We Still Know What We Want? — Ryo Lu, ex-Cursor \| AI Engineer  | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 193 | 295 |
| 889 | Service, Suffrage, and Starship Troopers | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 150 | 322 |
| 890 | AREX-2 - Harness or Model: Who Should Run the Loop? | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 139 | 410 |
| 891 | Why the Tech Right Lost Big This Week | podcast_episode | News | News | same | 155 | 388 |
| 892 | From prompt to panel: AI-generated visualizations in Kibana | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 228 | 370 |
| 893 | Chuck Schumer on Governing With (Or Without) Trump | podcast_episode | News | News | same | 125 | 401 |
| 894 | 7 Things Your AI Coworker Needs - Philipp Schmid, Google DeepMind | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 139 | 332 |
| 895 | Your AI Isn't the Advantage. Your Judgment Is - Sid Pednekar | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 156 | 374 |
| 896 | HUGE Claude Sonnet 6 LEAK, Anthropic's SECRET Fable 6?! GPT-6.2 Astra TODAY, & More! AI NE | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 167 | 363 |
| 897 | Your AI Agent Keeps Making the Same Mistakes - Sparsh Jain, CentralAgent AI | video | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | 152 | 384 |
| 898 | Ghostty's Creator Just Launched a New Terminal (Rex) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 159 | 319 |
| 899 | The Future of Video Production is Here! | video | AI and Software / Generative Media | Film and Video | jev | 155 | 186 |
| 900 | well this is bad | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 252 | 280 |
| 901 | 427 - Arcana Unleashed: Deadfall | podcast_episode | Tabletop RPG | Tabletop RPG | same | 119 | 291 |
| 902 | Skaldova Season 2 - Ep. 6: The Island in the Pond | podcast_episode | Tabletop RPG | Tabletop RPG | same | 126 | 230 |
| 903 | AI Agents Will Upend Investing Even More Than Coding - Frank Long, Coatue | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 154 | 240 |
| 904 | What did Baudrillard think about The Matrix? | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 213 | 213 |
| 905 | Stop Giving Your AI Agents API Keys - Kim Maida, Keycard & Mason Egger, Temporal | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 139 | 187 |
| 906 | How Netflix Evaluates AI When There's No Right Answer - Cameron Wolfe, Netflix | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 155 | 186 |
| 907 | The Revolution That Almost Destroyed the Soviet Empire | video | History | History | same | 148 | 187 |
| 908 | SaltEMike Reacts to Roadmap Roundup and More... | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 148 | 189 |
| 909 | “Tesla Hater” Finally Tries Full Self Driving | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 175 | 189 |
| 910 | Grimes Preview Clip \| Gods Don’t Give Gifts (2026) | video | Science Fiction and Fantasy | Film and Video | jev | 161 | 185 |
| 911 | Star Citizen 4.11 is NO MORE | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 272 | 399 |
| 912 | Kimi K3.1 weights OUT, open source computer use, SOTA image model, science model, Pika H3: | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 403 | 318 |
| 913 | Ripple 65B: A Chip Design Lab Just Beat Every US Open Model | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 128 | 346 |
| 914 | ComfyUI Image Size Explained: Empty Latent Image, Aspect Ratio and Batch Size | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 174 | 187 |
| 915 | Why Is Iran Covered In Holes? | video | History | History | same | 117 | 361 |
| 916 | Opus 5.5 Designed This Robot. I Just Built It. (And It WORKS!) | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 147 | 208 |
| 917 | Deepseek Just Released The Greatest Claude Code Workflow Ever | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 146 | 208 |
| 918 | The Breen Raid on Earth | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 130 | 225 |
| 919 | Don't Buy 3rd Party Ships! | video | News | News | same | 156 | 201 |
| 920 | The Voters Who Flipped Congress | podcast_episode | News | News | same | 167 | 182 |
| 921 | Why Waiting for the Next AI Model Can Pay Off - John Stecher, Blackstone & Scott Worland,  | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 196 | 184 |
| 922 | Every AI Business Ranked from Worst to Best | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 182 | 196 |
| 923 | How We Took an AI Agent From 41% to 97% Accurate - Milind Sunil Shah, Brainbase Labs | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 185 | 186 |
| 924 | AI BOOM ENDING?! Calls to PAUSE AI, GPT-6.2 Astra & Sol LEAKED, Fable 5.5 & Gemini 4! AI N | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 137 | 188 |
| 925 | Stop Making Your Customers Click Approve - Emil Chetty, Wise | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 175 | 190 |
| 926 | TypeScript Got Ported To Rust... And It's 3x Faster Than Go | video | AI and Software / Coding Agents & Software Factories | AI and Software / Software Engineering & DevOps | candidate | 114 | 186 |
| 927 | No AI, No Search | video | News | AI and Software / AI News & Launches | candidate | 141 | 387 |
| 928 | Our Smaller Model Beat Opus on Finance Tasks - Alexander Shevchenko, Ramp | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Models, Training & Research | candidate | 152 | 189 |
| 929 | AI Labs Will Trap You or Replace You - Dillon Rolnick, Nous Research | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 158 | 195 |
| 930 | The Back Row: An Audio Drama | podcast_episode | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 169 | 188 |
| 931 | Robots Will Be Trained on Video Games - Pim de Witte, General Intuition | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 117 | 370 |
| 932 | DnD one-shots that NAIL adventure design | video | Tabletop RPG | Tabletop RPG | same | 125 | 197 |
| 933 | How Ford Took Over Drag Racing | podcast_episode | History | History | same | 145 | 188 |
| 934 | Our 2026 Brazil GP predictions | podcast_episode | Lifestyle | News | candidate | 163 | 193 |
| 935 | Top 15 Tricks for INSTANTLY Better Claude Designs | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 241 | 191 |
| 936 | It's happening... | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 176 | 185 |
| 937 | Good PC Deals Still Exist! | video | Gadgets and Technology | Gadgets and Technology | same | 164 | 183 |
| 938 | Best Starships for the Apocalpyse | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 180 | 188 |
| 939 | Elon's AI Agent Has a Massive Cost Problem | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 133 | 200 |
| 940 | What is the Future of IDEs | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 143 | 296 |
| 941 | Caves of Chaos and Keep in the Heroes of the Borderlands 5.5 Starter Set! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 152 | 334 |
| 942 | #266. D&D Beyond's WORST Feature Fixed? | podcast_episode | Tabletop RPG | Tabletop RPG | same | 137 | 429 |
| 943 | A Landslide Victory for Democrats | podcast_episode | News | News | same | 164 | 321 |
| 944 | Don't Approve the AI Model. Approve the App - Doneyli De Jesus, Langfuse | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 148 | 383 |
| 945 | OpenAI's NEW GPT-ADA! GPT-6.2 Astra is Fable 5.5 Level?! Hy4 IS OUT, DeepSeek V5, & More!  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 223 | 309 |
| 946 | Why Datasite Stopped Building Its Own Parsing - Adit Abraham, Reducto & Raj Bakhru, Datasi | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 136 | 398 |
| 947 | Building the AI Agent Is Easy. Proving It's Safe Isn't - Jonathan Osborne, NatWest | video | AI and Software / Evals & Observability | AI and Software / Security & AI Safety | jev | 210 | 323 |
| 948 | Anthropic’s business is insane | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 134 | 413 |
| 949 | By R.L. Stine | video | Humor | Humor | same | 148 | 414 |
| 950 | Why AI Makes You 100x Faster but Not Your Company - Mitchell Troyanovsky, Basis | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 224 | 368 |
| 951 | Nate Silver On What the Polls Say — And What His Gut’s Telling Him \| The Ezra Klein Show | video | News | News | same | 155 | 267 |
| 952 | Why Trump Is Losing Young Men | video | News | News | same | 131 | 406 |
| 953 | Fate of the Galaxy - The BEST NEW Star Wars Game Is FREE! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 154 | 330 |
| 954 | Claude 2.0 Is Here. EVERYTHING in 15 Minutes | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 157 | 377 |
| 955 | Without Caching, Your AI Agent Costs 10x More - George Cameron, Artificial Analysis | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Agents & Harness Engineering | jev | 217 | 339 |
| 956 | North Korea stole $6.3 billion... and that’s not even the worst part | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 139 | 387 |
| 957 | Which MiniMax H3 model should you use? | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 134 | 443 |
| 958 | D&D: World of Warcraft Surprised Me | video | Tabletop RPG | Tabletop RPG | same | 175 | 358 |
| 959 | You don't need software anymore... | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 308 | 240 |
| 960 | MiniMax H3 in ComfyUI \| Character Swap, Talk, Sing & Timeline (Ep41) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 174 | 370 |
| 961 | The RPG companies that took on D&D in the 1990s | video | Tabletop RPG | Tabletop RPG | same | 124 | 422 |
| 962 | The First Apex Predator on Land | video | History | History | same | 120 | 260 |
| 963 | Mexico GP Driver Ratings | podcast_episode | Lifestyle | News | candidate | 153 | 221 |
| 964 | You've Never Lost $19 Billion. So Why Are You Playing It Safer Than Zuckerberg? | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 145 | 218 |
| 965 | NEW DeepSeek Harness - Super Agent! | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 143 | 219 |
| 966 | OLED iPad Mini is The Most Apple Product They've Ever Appled | video | Gadgets and Technology | Gadgets and Technology | same | 135 | 243 |
| 967 | The Ultimate Guide to Kling 4.0 | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 125 | 229 |
| 968 | A Guide to Election Night 2026 | podcast_episode | News | News | same | 185 | 182 |
| 969 | Make Your AI Agents Predictable With Graph Engineering - Zachary Blumenfeld, Neo4j | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 159 | 187 |
| 970 | Your AI Agents Shouldn't Care Where They Run - Nikhil Harithas, Factory | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | 117 | 189 |
| 971 | Better Search Took This AI Agent From 36% to 98% Accuracy - Aamir Shakir, Mixedbread | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 130 | 187 |
| 972 | Anthropic's RSI Breakthrough?! NEW Fable 5.5 Checkpoint, NEW GPT, DeepSeek Harness, & More | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 184 | 185 |
| 973 | Time for a Rebrand | video | News | AI and Software / AI News & Launches | candidate | 143 | 204 |
| 974 | You Can't Tell What's Real Anymore. Here's What Comes Next - Cristóbal Valenzuela, Runway | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 149 | 184 |
| 975 | Your Company Should Train Its Own AI Models - Will Brown, Prime Intellect | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 154 | 192 |
| 976 | Florida Learjet Crash - Second by Second 3D Replay with ATC audio \| God's Eye View | video | Visual Effects | News | candidate | 105 | 222 |
| 977 | My F-You To Sam Altman | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 146 | 202 |
| 978 | How our agent skills research, build, and test a complete Elastic integration | article | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | 180 | 196 |
| 979 | Debug a Slow Node.js App with OpenTelemetry, Elastic and AI | video | AI and Software / Software Engineering & DevOps | AI and Software / Evals & Observability | candidate | 148 | 202 |
| 980 | The Most Insane AI Film You'll See Today (Planet Hell) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 160 | 202 |
| 981 | Investigating Jared Kushner's Empire of Fraud & Corruption | video | News | News | same | 173 | 204 |
| 982 | Insane GitHub Repos To Actually 10x Claude Video Editing | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 157 | 201 |
| 983 | Normal-Looking Photos With Horrifying Backstories | video | History | History | same | 123 | 206 |
| 984 | Dory - NVIDIA's Looped Transformer | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 139 | 222 |
| 985 | A Political Rebellion in the Rio Grande Valley | podcast_episode | News | News | same | 201 | 196 |
| 986 | A Valid Key Let an AI Agent Delete Production - Sagar Batchu, Speakeasy | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 175 | 203 |
| 987 | AI Writes Code Faster Than Your Team Can Review It - Andrew Norrish, Sourcegraph | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 169 | 218 |
| 988 | HUGE CLAUDE MYTHOS 5.5 LEAK! Fable 5.5 INSANE, GPT-6.2 Astra, Gemini 4 Xenon & Carbon-H! A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 132 | 204 |
| 989 | Your AI Pilots Won't Move the P&L. Here's What Will - Adam Nahari, Apollo | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 159 | 190 |
| 990 | I Don't Fear AI Slop. I Fear Untold Stories - Zack Proser, WorkOS | video | AI and Software / Automation & No-Code AI | AI and Software / AI News & Launches | jev | 171 | 186 |
| 991 | Mexico GP Race Review | podcast_episode | News | News | same | 147 | 190 |
| 992 | The Alien Bounty Hunter of Star Citizen | video | Humor | Humor | same | 135 | 188 |
| 993 | I Made a Fruit Fly Review My Code - Nick Nisi, WorkOS | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 164 | 204 |
| 994 | Answer the Call - Talking Gifting Changes...Does this Kill the Grey Market? | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 172 | 445 |
| 995 | These 5 Words Cost 12% of Your Claude Code Usage | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 126 | 303 |
| 996 | We did VFX for Curry Barker's New Horror Short! (Mama Bear) | video | Visual Effects | Visual Effects | same | 132 | 428 |
| 997 | Salesforce Just Helped Microsoft. You're Picking The Winner Of A Trillion-Dollar Fight. | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 132 | 394 |
| 998 | GTA 6 on PC May be Coming Sooner than We Thought | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 143 | 461 |
| 999 | The World's First Fitness Resort ($40M) | video | Lifestyle | Lifestyle | same | 292 | 252 |
| 1000 | Want to Enjoy Music More? Go For a Run. | podcast_episode | Lifestyle | Lifestyle | same | 135 | 418 |

</details>
