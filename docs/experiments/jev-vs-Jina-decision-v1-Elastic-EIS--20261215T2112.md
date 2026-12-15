# Categorizer experiment: Jev vs Jina decision v1 (Elastic EIS)

Run `jev-vs-Jina-decision-v1-Elastic-EIS--20261215T2112`, started 2026-12-15 21:12 UTC. Offline only: AI Tube's ingest path still categorizes with Jev.

## Setup

| | |
|---|---|
| Items | 1000 items from the earlier run `jev-vs-Jina-decision-v1-local-5090-before-fix--20261215T2043`, so both runs cover identical items |
| Jev | `~typesafe/jev-latest` via OpenRouter decisions API, re-run live through production `classify_content` |
| Candidate | `jina-decision-v1-nvfp4` via elastic API at `.jina-decision-v1_decision` |
| Judge | Hermes `profile default`, profile `aitube`, blind, A/B order randomized per item |
| Judged | only items where the two labelings differ |
| Concurrency | 4 items in flight (latencies are under that load) |
| Taxonomy | 10 categories, 16 topics |

## Headline

- **Both models answered** on 1000 of 1000 items (Jev failed 0, Jina decision v1 (Elastic EIS) failed 0).
- **Same category:** 904 / 1000 (90.4%). **Same category and topic:** 822 (82.2%).
- **Judge on the 178 disagreements it ruled on:** Jina decision v1 (Elastic EIS) better 61 (34.3%), Jev better 114 (64.0%), tie 3 (1.7%).
  - Different category: Jina decision v1 (Elastic EIS) 31, Jev 62, tie 3 (of 96).
  - Same category, different topic: Jina decision v1 (Elastic EIS) 30, Jev 52, tie 0 (of 82).
- **Jina decision v1 (Elastic EIS) at least as good as Jev** (identical, judged better, or tie): 886 / 1000 (88.6%).
- **Judged acceptable** on disputed items (178): Jev 82.0%, Jina decision v1 (Elastic EIS) 63.5%.

## Latency (ms)

| | n | mean | p50 | p90 | p99 | max |
|---|---|---|---|---|---|---|
| Jev | 1000 | 183 | 163 | 249 | 474 | 1,189 |
| Jina decision v1 (Elastic EIS) | 1000 | 120 | 106 | 159 | 260 | 400 |
| Hermes judge | 178 | 7,086 | 6,771 | 9,328 | 14,658 | 16,150 |

Per item, Jina decision v1 (Elastic EIS) minus Jev: median -50 ms; Jina decision v1 (Elastic EIS) was faster on 919 of 1000 items (91.9%).

## By Jev's category

| Jev category | items | same category | same cat + topic | Jina decision v1 (Elastic EIS) better | Jev better | tie |
|---|---|---|---|---|---|---|
| Tabletop RPG | 60 | 100.0% | 100.0% | 0 | 0 | 0 |
| AI and Software | 570 | 98.4% | 84.0% | 32 | 59 | 0 |
| Gadgets and Technology | 59 | 98.3% | 98.3% | 0 | 1 | 0 |
| News | 92 | 64.1% | 64.1% | 12 | 21 | 0 |
| Humor | 19 | 63.2% | 63.2% | 1 | 5 | 1 |
| Science Fiction and Fantasy | 82 | 90.2% | 90.2% | 1 | 6 | 1 |
| Film and Video | 16 | 81.2% | 81.2% | 2 | 1 | 0 |
| Lifestyle | 57 | 54.4% | 54.4% | 10 | 16 | 0 |
| Visual Effects | 19 | 73.7% | 73.7% | 3 | 2 | 0 |
| History | 26 | 84.6% | 84.6% | 0 | 3 | 1 |

## Confusion matrix

Rows: Jev's category. Columns: Jina decision v1 (Elastic EIS)'s category.

| Jev \ cand | TR | AAS | GAT | N | Hum | SFAF | FAV | L | VE | His |
|---|---|---|---|---|---|---|---|---|---|---|
| Tabletop RPG | **60** | · | · | · | · | · | · | · | · | · |
| AI and Software | · | **561** | 6 | · | · | · | 3 | · | · | · |
| Gadgets and Technology | · | · | **58** | · | · | · | · | 1 | · | · |
| News | · | 18 | 5 | **59** | · | 1 | 7 | 1 | · | 1 |
| Humor | · | 1 | · | 1 | **12** | 1 | 3 | 1 | · | · |
| Science Fiction and Fantasy | 3 | 1 | · | 1 | · | **74** | 2 | · | 1 | · |
| Film and Video | · | 2 | · | · | · | · | **13** | · | 1 | · |
| Lifestyle | · | 2 | 5 | 9 | · | · | 9 | **31** | · | 1 |
| Visual Effects | · | 4 | · | 1 | · | · | · | · | **14** | · |
| History | · | · | · | · | · | 1 | 3 | · | · | **22** |

TR = Tabletop RPG, AAS = AI and Software, GAT = Gadgets and Technology, N = News, Hum = Humor, SFAF = Science Fiction and Fantasy, FAV = Film and Video, L = Lifestyle, VE = Visual Effects, His = History

## Topics

Where both picked a category that has topics (561 items), they chose the same topic 479 times (85.4%).

Most common topic disagreements:

| Jev topic | Jina decision v1 (Elastic EIS) topic | items |
|---|---|---|
| Coding Agents & Software Factories | Agents & Harness Engineering | 12 |
| Models, Training & Research | AI News & Launches | 8 |
| Search, RAG & Vector DBs | Software Engineering & DevOps | 7 |
| Software Engineering & DevOps | Coding Agents & Software Factories | 5 |
| Coding Agents & Software Factories | AI News & Launches | 3 |
| Generative Media | AI News & Launches | 3 |
| Coding Agents & Software Factories | Models, Training & Research | 3 |
| Memory & Context Engineering | Agents & Harness Engineering | 3 |
| Automation & No-Code AI | Agents & Harness Engineering | 2 |
| AI News & Launches | Security & AI Safety | 2 |
| Agents & Harness Engineering | AI Strategy & Forward-Deployed | 2 |
| AI News & Launches | Models, Training & Research | 2 |
| Security & AI Safety | AI News & Launches | 2 |
| MCP & Agent Interop | Agents & Harness Engineering | 2 |
| Models, Training & Research | Agents & Harness Engineering | 2 |

## Jina decision v1 (Elastic EIS) confidence

Its probability for the category it chose. If wins against Jev concentrate in the high buckets, the confidence could be used to choose between the two models per item.

| Confidence | items | same category as Jev | Jina decision v1 (Elastic EIS) better | Jev better | tie |
|---|---|---|---|---|---|
| 0.95–1.00 | 559 | 100.0% | 23 | 43 | 0 |
| 0.80–0.95 | 200 | 97.0% | 8 | 11 | 0 |
| 0.50–0.80 | 193 | 69.9% | 21 | 38 | 2 |
| 0.00–0.50 | 48 | 33.3% | 9 | 22 | 1 |

## Jev stability

Jev's live answer matched the category already stored on the item 991 / 1000 times (99.1%). Differences come from Jev not being fully deterministic or from taxonomy edits since the item was first categorized.

## Disagreements

| # | Title | Jev | Jina decision v1 (Elastic EIS) | Verdict | Judge's rationale |
|---|---|---|---|---|---|
| 1 | Fyre and Doomsday | History | Film and Video | jev | The content retrospectively explores the events and lessons of the 2017 Fyre Festival scandal, fitting History. It is not about movies, television, filmmaking, or video production, so Film and Video is not reasonable. |
| 2 | Every Tudor Black Bay in One Room - A Guide to the Current Collection | Gadgets and Technology | Lifestyle | jev | The content is a detailed guide to a collection of physical consumer products—wristwatches—including their specifications, movements, designs, and buying considerations. Gadgets and Technology is therefore a better fit than the broad Lifestyle category. |
| 3 | OpenAI Just Dropped GPT-6.3 Astra Persistent Mode (What Each Level Unlocks) | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | The content centers on an AI coding agent building software and compares its output, workflow, cost, and quality across effort levels, making Coding Agents & Software Factories the more specific fit. AI News & Launches is reasonable given the new-feature framing, but secondary to the hands-on coding-agent evaluation. |
| 4 | The Creepiest Phone Calls Ever Recorded | History | Science Fiction and Fantasy | jev | The video investigates a purported real series of events from 1993 and provides historical context on Men in Black reports. It is not about science-fiction or fantasy media, worldbuilding, or genre commentary. |
| 5 | IN subqueries break out of the WHERE clause in ES\|QL | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | The content is specifically about ES\|QL, Elasticsearch’s query language, making Search, RAG & Vector DBs the more specific fit. Software Engineering & DevOps is broader but still reasonable for database-query functionality. |
| 6 | How a Tiny Chip Became America’s Biggest Weapon | News | AI and Software / Inference & GPU Infrastructure | jev | The piece is primarily current-affairs reporting on U.S.–China technology policy and export controls, making News the better category. AI and Software with GPU infrastructure is reasonable because NVIDIA accelerators and semiconductor production are central, but the focus is geopolitical rather than technical infrastructure. |
| 7 | How FAST Can You Go Until You DIE? | Science Fiction and Fantasy | Visual Effects | tie | The content is a science explainer about physiological and relativistic speed limits, not science-fiction/fantasy media or visual-effects production. Both labels confuse presentation or speculative scenarios with the video's actual subject. |
| 8 | You Can't Vibe Code Your Business Rules Into Lean | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The content is about formal verification, software specifications, and defining business rules, which fits software engineering better than AI coding agents or software factories. |
| 9 | 15 Mind Blowing Ways to Use Claude in 2027 | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The content primarily showcases Claude Code as an AI coding assistant for building software and solving technical tasks, making Coding Agents & Software Factories the stronger fit. Agents & Harness Engineering is still reasonable because several examples involve autonomous loops and multi-agent workflows. |
| 10 | Our Most Worn Watches of the Year for 2026 (Over 40 Creators Featured) | Lifestyle | Gadgets and Technology | candidate | The content centers on wristwatches as physical consumer products, comparing models, prices, technologies, and collector preferences. Gadgets and Technology is therefore more specific and accurate than the general Lifestyle category. |
| 11 | I’ve Seen the Future and the Future is GOOD | AI and Software / Automation & No-Code AI | AI and Software / Agents & Harness Engineering | candidate | The content centers on running a local AI agent that builds and executes file-management tools, including agent permissions and sandboxing, making Agents & Harness Engineering the stronger fit. Automation & No-Code AI is also reasonable because the projects automate personal tasks without conventional deep engineering. |
| 12 | Squadron 42 Skipped The Game Awards \| It Probably Shouldn't Have | Science Fiction and Fantasy | News | candidate | The content is current-event commentary about Squadron 42's absence from The Game Awards and its marketing strategy. Its subject is a science-fiction game, but it is not primarily discussing the game's genre, story, or worldbuilding. |
| 13 | Why Random Numbers In Code Are Impossible | AI and Software / Security & AI Safety | AI and Software / Software Engineering & DevOps | candidate | The main subject is how pseudo-random number generators work in code, making Software Engineering & DevOps the closer fit. Security vulnerabilities are a substantial application of the concept, so B is also reasonable. |
| 14 | I Tested GPT-6.3 Astra. What You Need to Know. | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | jev | The content centers on hands-on capability, benchmark, cost, and performance analysis of a specific model, which fits Models, Training & Research more precisely. AI News & Launches remains reasonable because it covers a newly released model and frames the findings as launch commentary. |
| 15 | I Went Viral for Driving Coast-to-Coast. This Is the Real Story Since | Lifestyle | AI and Software / Robotics & Physical AI | candidate | The narrative is personal, but it centers on testing and documenting Tesla Full Self-Driving and other autonomous vehicles, which explicitly fits Robotics & Physical AI. Lifestyle is less appropriate because a more specific taxonomy category applies. |
| 16 | OpenAI Is So Back | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | jev | The content primarily evaluates a specific model’s capabilities through demos, benchmarks, cost comparisons, and real-world use, fitting Models, Training & Research. AI News & Launches is reasonable because it covers a new release, but it is less precise. |
| 17 | GPT-6.3 Astra is on ANOTHER LEVEL! OpenAI's Best AI Model! (Fully Tested) | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | jev | The content centers on testing and analyzing a specific model’s capabilities, benchmarks, cost, and multimodal performance, which fits Models, Training & Research better. AI News & Launches is still reasonable because it is framed around a new flagship model release. |
| 18 | wtf is Unhobbling & why your agent harness is holding Claude back | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | The content is primarily about agent-harness design, including instruction overhead, verification loops, and constraints that impair agent performance, so Agents & Harness Engineering is the more precise topic. Coding Agents & Software Factories is still reasonable because the audit and examples center on Claude Code. |
| 19 | O Block, 5 Years Later | News | Film and Video | jev | The content is journalistic reporting on crime reduction, community intervention, and media coverage in Chicago, so News fits best. It is delivered as a video documentary, but it is not primarily about film, television, filmmaking, or video production. |
| 20 | The Chips at the Center of Everything | News | Gadgets and Technology | jev | The episode uses current US–China tensions and congressional testimony to explain semiconductors as a geopolitical and national-security issue, making News the better fit. It is not primarily about consumer electronics, gadget reviews, or physical product coverage as defined by Gadgets and Technology. |
| 21 | Master 97% of Claude Duet in Under 23 Minutes | AI and Software / Automation & No-Code AI | AI and Software / Agents & Harness Engineering | jev | The content is a practical, largely no-code setup and productivity walkthrough for a business/personal AI assistant, which directly fits Automation & No-Code AI. It discusses an agent, but not agent architecture, loops, tool engineering, or runtime design in the sense intended by Agents & Harness Engineering. |
| 22 | Reacting to our 2026 F1 Championship table predictions | Lifestyle | News | candidate | The content is sports commentary reviewing current F1 championship results, which fits general current-events reporting under News better than Lifestyle. It is not primarily about the hosts’ personal lives or general vlogging. |
| 23 | Nice One, Microsoft | News | AI and Software / AI News & Launches | candidate | This is a technology-news roundup led by AI governance and security stories, with additional software-platform coverage, so AI and Software is more specific than general News. AI News & Launches is imperfect but reasonable for its reporting-and-commentary format. |
| 24 | Why Every Influencer Is Suddenly Going Broke At The Same Time | News | AI and Software / AI News & Launches | jev | The content is economic commentary on the influencer industry and creator-platform dynamics; AI appears only incidentally as a destination for venture capital. News is therefore more accurate than AI and Software. |
| 25 | Members Only Videos are a HUGE Problem on YouTube | Film and Video | AI and Software / Software Engineering & DevOps | jev | The content is commentary about YouTube’s video-platform policies and their impact on creators and viewers, fitting Film and Video. It is not about software engineering, DevOps, programming, or AI. |
| 26 | I Tried Rivian's Point to Point Autonomy: Here's What Happened | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content centers on testing Rivian’s autonomous-driving system, which fits Robotics & Physical AI’s explicit inclusion of autonomous vehicles. Gadgets and Technology is reasonable because it involves a consumer vehicle, but it is less precise than the AI-focused category and topic. |
| 27 | Rivian Gave me Access to Their Self Driving - It’s Impressive | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | The content focuses on Rivian’s autonomous-driving system and its real-world behavior, which directly fits autonomous vehicles under Robotics & Physical AI. It is not primarily a review of the vehicle as consumer hardware. |
| 28 | AFK Engineering (Part 2): Gemini Managed Agents — Philipp Schmid, Google DeepMind | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | The PR reviewer is a coding-agent use case, so A is reasonable, but the content primarily covers managed agent infrastructure, tool execution, sandboxes, persistent state, credentials, and secure external-service access, making Agents & Harness Engineering the better fit. |
| 29 | AI ruined google docs. I removed it. | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | The content centers on using Claude as a coding assistant to build a browser extension that removes Gemini features, making Coding Agents & Software Factories the better fit. It critiques an existing AI product integration rather than reporting AI news or a launch. |
| 30 | Nano Banana 3 + Claude PRINTS the Most Beautiful Web Designs | AI and Software / Generative Media | AI and Software / Automation & No-Code AI | jev | The content primarily demonstrates AI image generation and AI-assisted visual design for layered websites, directly matching Generative Media. Although the workflow is accessible without deep coding, automation and no-code business processes are secondary. |
| 31 | Music Assistant is WAY More Powerful Than I Thought! | AI and Software / Automation & No-Code AI | AI and Software / Software Engineering & DevOps | candidate | The content primarily covers a non-AI open-source smart-home music platform, its integrations, and software features. AI radio is only one feature, so Automation & No-Code AI overstates the AI focus. |
| 32 | Abu Dhabi GP Driver Ratings | Lifestyle | News | jev | This is sports commentary and analysis, not current-events or world-affairs reporting. Because the taxonomy has no sports category, Lifestyle is the stated default when no more specific category fits. |
| 33 | Google's New Way Of Designing With AI Is Actually Insane | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The content primarily covers Claude using AI skills and developer tools to build and improve website code, making Coding Agents & Software Factories the more specific fit. Agents & Harness Engineering is reasonable because it discusses agent skills, tool use, and Chrome DevTools MCP, but it is less precise. |
| 34 | Episode 46 \| Jenny White \| Strategic Account Director at Televerde | Lifestyle | AI and Software / AI Strategy & Forward-Deployed | jev | The episode is primarily a personal career and rehabilitation story centered on sales, mentorship, and life after incarceration; AI is only a secondary point of comparison. Lifestyle is the reasonable default, while AI Strategy & Forward-Deployed overstates the AI focus. |
| 35 | They’re finally doing it | News | AI and Software / AI News & Launches | jev | This is a general tech-news roundup spanning AI music policy, corporate accounting, privacy, security, and market developments. AI is the lead story but not the dominant subject of the full content. |
| 36 | One Planet Cost Me 12 Ships \| Total War in Space Meets Empire at War \| Blackwatch Command  | Science Fiction and Fantasy | Tabletop RPG | jev | The content concerns a science-fiction space strategy video game, making Science Fiction and Fantasy the closest available category. It is neither a tabletop game nor an RPG. |
| 37 | Doug DeMuro Thinks The Rivian R2 is the Best EV Ever? | Lifestyle | News | candidate | The content reports and comments on a forthcoming EV, its market prospects, and competition, making News more fitting than the Lifestyle fallback. |
| 38 | 10 Incredible New RTS Mods You Need to Try! | Lifestyle | Film and Video | jev | The content is about playing RTS game mods, which does not fit Film and Video’s focus on movies, TV, filmmaking, or video production. With no video-game category available, Lifestyle is the taxonomy’s stated default. |
| 39 | How Elasticsearch ES\|QL queries files on S3 without indexing | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | The content is a technical deep-dive into a database-style query engine, distributed execution, schema inference, and S3 data federation, so Software Engineering & DevOps is the better fit. It is not about search, RAG, embeddings, vector databases, or Elasticsearch's search capabilities. |
| 40 | Pomelli can now turn your photos and video clips into short promo videos. | AI and Software / Generative Media | AI and Software / AI News & Launches | candidate | The content primarily reports a Google Labs product launch and summarizes its new features, making AI News & Launches the stronger topic. Generative Media is also reasonable because Pomelli creates AI-assisted video and motion content. |
| 41 | The Darién Gap: The Deadliest Jungle On Earth | News | History | jev | The content primarily explains the Darién Gap as a present-day geopolitical and migration crisis, which fits general world-affairs reporting under News. Historical material such as the Darién Scheme is supporting context rather than the main subject. |
| 42 | The Wildest AI Film Trailer You'll See Today: Terminator Dragon (HappyWan) | Science Fiction and Fantasy | AI and Software / Generative Media | jev | The content is primarily a science-fiction fan trailer reimagining Terminator, while its AI-generated production makes Generative Media a reasonable but secondary classification. |
| 43 | Abu Dhabi GP Race Review | News | Film and Video | jev | The content reviews and comments on a recent Formula 1 race, so News is the closest available category despite the taxonomy lacking sports. Film and Video concerns movies, TV, filmmaking, or video production, not sports coverage. |
| 44 | Tesla Owner Drives the 2027 BMW X5 - This Ruined Me | Lifestyle | Gadgets and Technology | candidate | The content is primarily a review and comparison of a physical consumer technology product, the 2027 BMW X5, so Gadgets and Technology is the best available category. Lifestyle is too broad and does not capture the review's focus on the vehicle's hardware, features, and performance. |
| 45 | RivianOS 2 \| Rivian | AI and Software / AI News & Launches | AI and Software / Robotics & Physical AI | jev | The content announces a Rivian vehicle-software update and redesigned interface, making AI News & Launches the better fit. It does not meaningfully discuss robotics, autonomous driving, or embodied AI. |
| 46 | The 100-Year Plan to Transform Scotland | News | Lifestyle | candidate | This is an environmental conservation documentary about a long-term rewilding project, not current-events reporting. With no nature or environment category, Lifestyle is the reasonable default. |
| 47 | Inference Engineering for Coding Agents — Philip Kiely, Baseten | AI and Software / Inference & GPU Infrastructure | AI and Software / Coding Agents & Software Factories | jev | The content uses coding agents as the workload but primarily examines model routing, caching, kernel optimization, memory movement, latency, and inference cost, making Inference & GPU Infrastructure the stronger topic. Coding Agents & Software Factories remains reasonable because the optimization is specifically framed around coding-agent systems. |
| 48 | The End of the Cybertruck, a Culture War on Wheels | News | Gadgets and Technology | candidate | The piece is primarily a retrospective on a physical consumer technology product—its design, performance, pricing, sales, and failure—so Gadgets and Technology is the more specific fit. News remains reasonable because the discontinuation and political controversy are current-events reporting. |
| 49 | Dario is at it again... | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | candidate | The content centers on AI safety, governance, recursive self-improvement risks, and proposed mandatory pacing of frontier development, making Security & AI Safety the more specific fit. AI News & Launches is reasonable because it comments on a new essay and Anthropic announcement, but those developments serve the safety-policy discussion. |
| 50 | Reaction to Abu Dhabi GP qualifying | News | Film and Video | jev | The content reports and analyzes a current Formula 1 qualifying event, so News is the best available category. Film and Video concerns movies, TV, filmmaking, or video production, not sports content merely delivered as a video or podcast. |
| 51 | Under 40 Hours! Porsche Taycan Cannonball Run - Pushing For The NY To LA Electric Record | Lifestyle | Gadgets and Technology | candidate | The content centers on a Porsche Taycan’s EV hardware, charging performance, battery management, and charging infrastructure during a record attempt, so Gadgets and Technology is the stronger category. Although the format includes a road trip, Lifestyle does not capture its primary automotive-technology focus. |
| 52 | Judgement Is the Last Job — Ishaan Dey, Google DeepMind | AI and Software / Agents & Harness Engineering | AI and Software / AI Strategy & Forward-Deployed | candidate | The content primarily presents AI product-development strategy: adapting products as models improve, revisiting assumptions, enabling user-led innovation, and preserving human judgment. Agent swarms, plugins, and interfaces make B reasonable, but they serve as examples rather than a technical focus on agent architecture or harness construction. |
| 53 | I Just Bought 10,000 Shares of Rivian. Here’s Why I’m Not THAT Crazy | Lifestyle | News | jev | This is a personal investment thesis and ongoing portfolio-documentation series, not primarily current-events reporting. With no finance category, Lifestyle is the taxonomy’s reasonable default. |
| 54 | I hacked Alexa!!! NO MORE ADs | AI and Software / Automation & No-Code AI | Gadgets and Technology | candidate | The content is about customizing an Amazon Echo Show, a consumer smart-home device, through an Alexa skill and Home Assistant. ChatGPT is only an installation aid, so the no-code AI automation topic is not a reasonable description. |
| 55 | Jesse Eisenberg Is Trying to Be Good, but Fame Keeps Getting in the Way | Lifestyle | Film and Video | jev | The content is primarily a personal interview about Eisenberg's identity, anxiety, guilt, fame, and life experiences, making Lifestyle the better fit. Film and Video remains reasonable because his acting career and new film provide the interview's context, but film analysis or production is not the main focus. |
| 56 | Uh... Is Encryption Broken Now? | News | AI and Software / Security & AI Safety | candidate | The content primarily concerns encryption security, post-quantum cryptography, and claims about AI compromising RSA, which directly fits AI and Software’s Security & AI Safety topic. Its news format does not outweigh the taxonomy’s more specific security category. |
| 57 | Purging The Witch Wood of Godless Horrors \| BODYCAM | Science Fiction and Fantasy | Film and Video | jev | The content is a gameplay video centered on a cursed witch forest and supernatural monsters, making fantasy media the closest taxonomy fit. Film and Video is intended for movies, TV, filmmaking, or video-production commentary, not general video-game gameplay. |
| 58 | Reaction to Abu Dhabi GP practice | News | Film and Video | jev | The content is current sports-event reporting and analysis, so News is the closest available category. Film and Video concerns screen media or production, not Formula 1 coverage. |
| 59 | I tried Amazon's new open-weight model... can it beat China? | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | jev | The content primarily reports and comments on Amazon’s model launch, positioning, licensing, and competitive claims, so AI News & Launches is the better fit. Models, Training & Research is still reasonable because it discusses benchmark performance and coding capabilities. |
| 60 | Portal 2's Source Code Leaked (and it's hilarious) | Humor | AI and Software / Software Engineering & DevOps | jev | The video’s primary purpose is comedic entertainment built around funny developer comments, so Humor is the better fit. Software Engineering & DevOps is still reasonable because the material directly concerns source code, technical debt, and development practices. |
| 61 | These FREE AI Tools are INSANE \| FREE & LOCAL #1 | AI and Software / Generative Media | AI and Software / AI News & Launches | jev | The episode showcases and demonstrates AI tools for image, 3D, voice, video, and VFX generation, making Generative Media the more specific fit. AI News & Launches is still reasonable because the format is an open-source AI news roundup. |
| 62 | Build a Coding Agent Harness From an Empty Loop — Tejas Kumar, IBM | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | The content primarily teaches agent-loop and harness architecture—tools, permissions, budgets, context management, and task phases—so Agents & Harness Engineering is the stronger fit. Coding Agents & Software Factories is still reasonable because the harness is explicitly built for a coding agent. |
| 63 | M-M-Max Headroom Showed Us The Future | Science Fiction and Fantasy | Film and Video | jev | Max Headroom is a science-fiction media character, and the content analyzes his television history and prescient portrayal of virtual personalities. Film and Video is reasonable but less specific than Science Fiction and Fantasy. |
| 64 | From 52k to 112k log lines/s: 3 settings and logsdb_columnar in Elasticsearch | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | The content centers on Elasticsearch indexing, storage, and query trade-offs, and Elasticsearch is explicitly covered by Search, RAG & Vector DBs. Software Engineering & DevOps is also reasonable because the benchmark concerns production log ingestion and monitoring infrastructure, but it is less specific. |
| 65 | The Anthropic Situation | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | candidate | The content primarily reports and comments on a viral controversy about Anthropic and Claude, so AI News & Launches is the better fit. Models, Training & Research is still reasonable because the discussion analyzes specific model behavior and research claims. |
| 66 | I didn't expect this from Amazon | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | The content centers on evaluating a specific model’s benchmarks, capabilities, cost, and practical performance, which fits Models, Training & Research more precisely. AI News & Launches is still reasonable because the evaluation is framed around Amazon’s new model release. |
| 67 | Our 2026 Abu Dhabi GP predictions | Lifestyle | Film and Video | jev | The content is about Formula 1 race predictions, not movies, TV, filmmaking, or video production. With no sports category available, Lifestyle is the taxonomy’s stated default when no more specific category fits. |
| 68 | Laravel Rust Has Landed And It's Fast (Explained in 5 minutes) | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The main subject is Laravel's Rust implementation, including type safety, async concurrency, and server performance, so Software Engineering & DevOps fits best. Coding agents are a significant supporting angle but not the primary focus. |
| 69 | Anthropic just cracked Internet Encryption | AI and Software / Security & AI Safety | AI and Software / AI News & Launches | candidate | The video mainly reports and speculates about an unconfirmed Anthropic breakthrough, so AI News & Launches fits better than a technical security deep-dive. Security & AI Safety remains reasonable because the alleged breakthrough concerns encryption vulnerabilities. |
| 70 | Qatar GP Driver Ratings | Lifestyle | Film and Video | jev | The content is about Formula 1 driver performance, not movies, TV, filmmaking, or video production. With no sports category available, Lifestyle is the taxonomy’s reasonable default. |
| 71 | Is it finally over? | News | Gadgets and Technology | jev | This is primarily a roundup of current tech-industry news, including chip prices, congressional scrutiny, software, and legal disputes. It is not mainly a consumer-gadget review or hardware-focused product feature. |
| 72 | The biggest launch in gaming history has one major flaw... | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The content is primarily about reverse engineering, static recompilation, system-call translation, and GPU shader porting; Claude is only an enabling detail rather than the main subject. |
| 73 | 430 - Exploring the World of Warcraft (Preview) | Science Fiction and Fantasy | Tabletop RPG | jev | The episode is primarily about Warcraft as a fantasy franchise, including its history, lore, worldbuilding, and cultural influence. The secondary focus on material gamemasters can borrow makes Tabletop RPG reasonable, but less precise. |
| 74 | Pilots Landing During LAX Earthquakes - 3D Replay in God's Eye View | News | AI and Software / Generative Media | jev | The content primarily reports and reconstructs current earthquake events affecting LAX, making News the correct category. The 3D visualization is a presentation method, not the subject, and there is no meaningful focus on generative AI media. |
| 75 | Qatar GP Race Review | Lifestyle | Film and Video | jev | The content is sports commentary about a Formula 1 race, and since the taxonomy has no sports category, Lifestyle is the designated fallback. Film and Video concerns movies, TV, filmmaking, or video production—not merely content delivered as a video. |
| 76 | I am One Failure Away From Data Loss | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | The video centers on configuring HexOS/TrueNAS, peer-to-peer backups, and data-protection practices, which fits Software Engineering & DevOps better than a hardware-focused gadget review. The NAS hardware makes A reasonable, but it is secondary to the software and backup workflow. |
| 77 | Reaction to Qatar GP qualifying | News | Film and Video | jev | The content reports and comments on a current Formula 1 qualifying event, making News the closest available category. Film and Video concerns movies, TV, filmmaking, or video production, not sports commentary merely presented as a video. |
| 78 | 94% Fewer Tokens? I Tested Gortex With Claude Code | AI and Software / Search, RAG & Vector DBs | AI and Software / Coding Agents & Software Factories | candidate | The content primarily demonstrates a code-knowledge tool used by Claude Code to improve an AI coding agent's context gathering and token efficiency, so Coding Agents & Software Factories is the best fit. Search, RAG & Vector DBs is reasonable because Gortex retrieves relevant code relationships through a knowledge graph, but that is secondary to the coding-agent workflow. |
| 79 | Pedro Pascal’s Life Began With a Rupture. He’s Still Coming to Terms With It. | Lifestyle | Film and Video | jev | The interview is primarily about Pascal’s personal history, trauma, family, and healing, making Lifestyle the closer fit. Film and Video remains reasonable because his acting career and new film provide substantial context. |
| 80 | you need to try Nod RIGHT NOW!! (n8n's open-source AI agent) | AI and Software / Security & AI Safety | AI and Software / Agents & Harness Engineering | jev | The content covers an autonomous, self-hosted agent, so A is reasonable, but its central focus is Nod's security architecture and prompt-injection resistance. B is the more specific and accurate topic. |
| 81 | Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean | AI and Software / Inference & GPU Infrastructure | AI and Software / AI Strategy & Forward-Deployed | jev | The content focuses on replacing general-purpose LLM inference with a specialized decision model to reduce latency, cost, and invalid outputs, which fits Inference & GPU Infrastructure. It is a technical inference-optimization case study rather than enterprise AI strategy or team adoption. |
| 82 | Paradropping Into a Nightmare \| Arma 3 | History | Film and Video | tie | This is Arma 3 gameplay set during a fictionalized D-Day operation, not historical exploration or film/TV and video-production content. Neither label fits the taxonomy well. |
| 83 | How to Make Pro-Level AI Animation (Complete Guide) | Visual Effects | AI and Software / Generative Media | candidate | The content primarily teaches an AI-driven animation workflow using generative video and image tools, which directly matches AI and Software / Generative Media. Visual Effects is reasonable given the animation-production techniques, but it is less specific to the content's central focus on AI generation. |
| 84 | Your p95 hides 95% of requests; ES\|QL histogram charts don't | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | The content is about latency monitoring and visualization with ES\|QL, which fits Software Engineering & DevOps. Although it uses Elasticsearch, it is not about search, RAG, embeddings, or vector databases. |
| 85 | I just upgraded my free AI VFX PIPELINE | Visual Effects | AI and Software / Generative Media | candidate | The content is explicitly about an AI video-generation workflow in ComfyUI, which directly matches Generative Media, including AI filmmaking and creative workflows. Visual Effects is also reasonable because the techniques are applied to VFX production, but it is less specific. |
| 86 | Directors React to Bad & Great CGi #2 (ft. Brad Bird) [EXTENDED CUT] | Film and Video | Visual Effects | candidate | The central framing is directors analyzing good and bad CGI, making Visual Effects the more specific fit. Film and Video is still reasonable given the discussion of directing animated and live-action films. |
| 87 | From Wirecutter: Don’t let Inflated Prices Ruin your Black Friday | Lifestyle | Gadgets and Technology | jev | The content is general consumer-shopping and personal-finance advice about finding genuine Black Friday savings, so Lifestyle is the best fit. It is not specifically about consumer electronics or hardware, making Gadgets and Technology unreasonable. |
| 88 | Unlikely Allies | Science Fiction and Fantasy | Tabletop RPG | jev | The title and description suggest a fantasy conflict or narrative, with no evidence of tabletop role-playing, campaigns, game mechanics, minis, or other RPG-specific content. |
| 89 | Space DOJO | Humor | Film and Video | jev | The content is primarily a comedic sketch whose central purpose is humor. Although it is presented as a short film, it is not mainly about film, filmmaking, or video commentary. |
| 90 | Execution Is Free. How Ambitious Are You? — Jason Liu, OpenAI | AI and Software / AI News & Launches | AI and Software / AI Strategy & Forward-Deployed | candidate | The content is strategic commentary on how AI changes creative and technical work, professional identity, judgment, and ambition, which fits AI Strategy & Forward-Deployed. It is not primarily reporting AI news, launches, or company announcements. |
| 91 | Don’t Let Go: My Balloon Training for the Macy’s Thanksgiving Day Parade | Lifestyle | Film and Video | jev | The content is a behind-the-scenes experiential feature about parade preparation and balloon-handler training, so Lifestyle is the best available fit. It is not about filmmaking, video production, movies, or television analysis, making Film and Video unreasonable. |
| 92 | Math's million dollar problem is solved... and nobody knows how | AI and Software / AI News & Launches | AI and Software / Coding Agents & Software Factories | jev | The content mainly reports and critiques a newsworthy AI-generated mathematical-proof claim rather than examining coding-agent workflows or software production. Coding Agents is plausible because Claude generated Lean code, but it is secondary to the news commentary. |
| 93 | I’m Sorry for Making This - Game Mashups Explained | AI and Software / Generative Media | AI and Software / AI News & Launches | jev | The content examines AI-generated creative game mashups and modding workflows, making Generative Media the closer fit. It is not primarily reporting AI product launches or industry news. |
| 94 | Our 2026 Qatar GP predictions | Lifestyle | Film and Video | jev | The content is sports commentary and predictions about Formula 1, not filmmaking, movies, TV, or video production. Since the taxonomy has no sports category, Lifestyle is the reasonable fallback. |
| 95 | Las Vegas GP Driver Ratings | Lifestyle | News | candidate | The content analyzes and comments on a recent Formula 1 race, making News the closest available category for current-event reporting. It is not about personal life or general vlogging, so Lifestyle is not reasonable. |
| 96 | Independent filmmakers in India bring big-screen stories to life with Google Flow. | Film and Video | AI and Software / Generative Media | candidate | The content centers on Google Flow as an AI tool for generating films and enabling AI-assisted creative workflows, which directly matches Generative Media. Film and Video is adjacent, but it misses the defining AI focus. |
| 97 | Trump's Mission to Get Jensen Huang Back at Nvidia | News | AI and Software / AI News & Launches | candidate | The episode reports and analyzes leadership news at Nvidia and its effects on the AI industry and markets, fitting AI News & Launches more specifically than general News. The presidential and national-security focus makes B reasonable but less precise. |
| 98 | Jensen is back | News | AI and Software / AI News & Launches | candidate | The content is primarily commentary on Nvidia leadership, valuation, and its role in AI infrastructure, making AI News & Launches the more specific fit. News is still reasonable because the story centers on a current corporate and national-security event. |
| 99 | Your Components Are Agent Tools Now (UI SDK) | AI and Software / MCP & Agent Interop | AI and Software / Agents & Harness Engineering | jev | The content focuses on structured UI components and APIs that agents can use directly, matching MCP & Agent Interop’s emphasis on designing tools and generative UI for agents. Agents & Harness Engineering is reasonable but less specific. |
| 100 | Mac Gaming is Solved But Not By Apple | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | The content primarily examines a software-based virtualization and compatibility tool for running PC games on macOS, making non-AI software the better fit. Mac hardware performance is tested, but the physical devices are secondary to the software solution. |
| 101 | Harness Adapters - Fit Your Model to Your Harness | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | jev | The content centers on optimizing an AI coding model for coding-agent harnesses and improving software-task completion, making Coding Agents & Software Factories the more specific fit. Models, Training & Research is also reasonable because LoRA fine-tuning, PPO methodology, and training-data selection are substantial parts of the discussion. |
| 102 | ES\|QL Data Federation: Elasticsearch now queries data where it lives | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | The content concerns Elasticsearch as a general data-query and federation platform, making Software Engineering & DevOps the better fit. It is not primarily about search, RAG, embeddings, or vector databases. |
| 103 | How to query Amazon S3 from Elasticsearch with ES\|QL, no ingest required | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | The content centers on Elasticsearch, which is explicitly covered by Search, RAG & Vector DBs, though Software Engineering & DevOps remains reasonable because the feature concerns database querying and data federation rather than AI retrieval. |
| 104 | I Rebuilt the Maduro Raid in God’s Eye View | Visual Effects | AI and Software / Generative Media | jev | The content is primarily a news-style reconstruction and analysis of a military raid, so neither label captures its main subject. Visual Effects is closer because the presentation relies on a 3D reconstruction, while there is no clear indication that generative AI media is central. |
| 105 | This Tiny Chip Trains Its Own Neural Network in 18 Seconds | AI and Software / Models, Training & Research | AI and Software / Robotics & Physical AI | jev | The content focuses on neural-network training, backpropagation, optimization, performance, and accuracy on a microcontroller, which fits Models, Training & Research. The chip is embedded hardware, but the content is not primarily about robots, embodied agents, or autonomous physical systems. |
| 106 | How Delta Force Captured Maduro — Reconstructed in God's Eye View | Visual Effects | AI and Software / Generative Media | jev | The content uses 3D visualization and rendering to reconstruct a military operation, fitting Visual Effects. Nothing indicates that God's Eye View is an AI generative-media tool, so A is not supported. |
| 107 | CIG States Their Position on Pay to Win in Star Citizen | News | Film and Video | jev | The content reports and comments on a current developer statement about proposed monetization in Star Citizen, making News the closest fit. It is not about movies, TV, filmmaking, or video production. |
| 108 | Herdr Finally Has a Desktop App (And It's Wildly Customizable) | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The app primarily manages coding agents such as Claude Code and Codex, making Coding Agents & Software Factories the more specific topic. Agents & Harness Engineering is also reasonable because the content covers long-running agents, remote execution, and multi-agent coordination. |
| 109 | The “Good Guys” Just Sold Out | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | candidate | The central focus is Anthropic’s safety commitments, ethical governance, and defense partnerships, making Security & AI Safety more specific. AI News & Launches is still reasonable because the discussion is framed as commentary on an IPO and company developments. |
| 110 | OpenAI is Cooked | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | candidate | The video is primarily commentary on public reactions to AI models and their perceived capabilities, making AI News & Launches the better fit. Coding-agent use is a major example, so A remains reasonable but less representative of the overall focus. |
| 111 | I Played GTA VI at 60 FPS | AI and Software / Generative Media | Gadgets and Technology | candidate | The content is primarily a consumer-tech experiment involving a PS5, capture card, RTX 5090, DLSS, and frame generation. Although AI techniques are involved, it is not about generative-media tools or creative generation workflows. |
| 112 | Anthropic Ran 1,000 AI Agents For 8 Days. Yours Still Needs The Same Thing Explained Again | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | The content concerns long-running agents, so A is reasonable, but its central focus is structuring, centralizing, and updating the context and instructions agents use. That makes Memory & Context Engineering the more specific fit. |
| 113 | Gemini 4 Neon is ON FIRE! | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | jev | The content primarily evaluates a specific model’s capabilities through benchmarks and hands-on tests, which directly matches Models, Training & Research. AI News & Launches is reasonable because it covers a new model, but it is less specific. |
| 114 | Gemini 4 Neon is ridiculous... | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | jev | The content centers on capability and benchmark analysis of a specific model, including coding and computer-use demonstrations, which fits Models, Training & Research best. AI News & Launches is also reasonable because it discusses a newly released model and its competitive significance. |
| 115 | The only software that didn’t break this week... | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The content is primarily a technical discussion of Solid 2.0, its async primitives, APIs, and framework design, so Software Engineering & DevOps is the best fit. Coding-agent support is a secondary feature rather than the main subject. |
| 116 | The Gigantic Machine Deep Under Antarctica | News | Gadgets and Technology | jev | The content is a current Nobel Prize–framed report and explainer about IceCube and neutrino astronomy, making News reasonable. Gadgets and Technology is specifically for consumer electronics and physical consumer products, not scientific instruments. |
| 117 | What it takes to set intelligence free — Fabian Hedin, Lovable | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The content focuses on infrastructure and workflows that enable long-running coding agents to generate reliable software, making Coding Agents & Software Factories the more specific topic. Agents & Harness Engineering is still reasonable because durable runtimes, sandboxes, forking, and agent loops are central. |
| 118 | ‘Did A.I. Break the Internet?’ and Other Things We’ve Worried About This Week | AI and Software / Security & AI Safety | AI and Software / AI News & Launches | jev | The content primarily examines software vulnerabilities, rushed security patches, technical debt, and outages accelerated by AI-based bug discovery, which squarely fits Security & AI Safety. It is current-event commentary, but not chiefly about AI product launches or general AI-industry news. |
| 119 | Post-Training Gemini 4 for Real Engineering Work — Melvin Johnson, Google DeepMind | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | jev | The talk is specifically about training and evaluating Gemini as a coding agent for real engineering workflows, making Coding Agents & Software Factories the more precise topic. Models, Training & Research is also reasonable because post-training and reinforcement learning are central. |
| 120 | you need to learn Git RIGHT NOW!! | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | The content is fundamentally a Git and GitHub fundamentals tutorial covering commits, branches, remotes, pull requests, and merge conflicts. AI coding agents provide motivation and context, but the main subject is non-AI software development tooling and version-control workflow. |
| 121 | I Tested Astra 6.2 vs. Fable 5.2 on 12 Real Use Cases | AI and Software / Models, Training & Research | AI and Software / Evals & Observability | jev | This is primarily a capability and benchmark comparison of two specific AI models, which directly matches Models, Training & Research. Evals & Observability is reasonable because it measures quality, speed, and cost, but the focus is the models’ comparative performance rather than evaluation methodology or production monitoring. |
| 122 | How many calories are in the sun? | Humor | Film and Video | jev | The content uses absurd scientific calculations and exaggerated Big Mac comparisons primarily for comedy, fitting Humor. Film and Video is too broad and does not describe the subject or purpose. |
| 123 | Our 2026 Las Vegas GP predictions | Lifestyle | News | jev | The content is sports prediction and banter rather than current-events reporting. With no sports category available, Lifestyle is the taxonomy’s default fallback. |
| 124 | Google Just Released Something To Fix AI Agent's Biggest Problem | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The content specifically improves Claude Code’s behavior when working in software repositories, making Coding Agents & Software Factories the more precise topic. Agents & Harness Engineering is still reasonable because it discusses agent rules, reliability, and distraction control. |
| 125 | So WTF Happened Here? | News | Gadgets and Technology | jev | The content is primarily a current tech-news roundup led by reporting on an FAA network failure. It is not mainly a consumer-electronics review or other hardware-focused gadget content. |
| 126 | People Are Super Weird About The Moon (And Always Have Been) | Lifestyle | History | jev | The content primarily examines a behavioral-health claim using scientific studies and cognitive psychology, rather than exploring history as its main subject. Lifestyle is the taxonomy’s default when no more specific category fits and is therefore more reasonable. |
| 127 | I love you so jevving much — Diogo Almeida, TypeSafe AI | AI and Software / Models, Training & Research | AI and Software / Agents & Harness Engineering | candidate | The central focus is building reliable, machine-native autonomous systems beyond chatbots, making Agents & Harness Engineering the stronger fit. Models, Training & Research is still reasonable because the argument substantially examines RLHF and how model training affects reliability. |
| 128 | The Ultraviolent, Wildly Successful, Uniquely American Phenomenon of Grand Theft Auto: 13  | News | AI and Software / Software Engineering & DevOps | jev | The content is current reporting and cultural commentary about GTA VI’s release and the video-game industry, not software engineering or DevOps. News is the closest available category. |
| 129 | FAA Ground Stop - 3D Replay in God's Eye View | News | AI and Software / Generative Media | jev | The content reports and reconstructs a current aviation incident involving an FAA ground stop and infrastructure failure. Although it uses a 3D visualization tool, it is not about AI-generated media or its creation workflow. |
| 130 | Hack ANYTHING | AI and Software / Coding Agents & Software Factories | AI and Software / Security & AI Safety | jev | The content centers on ChatGPT autonomously generating, patching, and modifying software to add device integrations and automations. Reverse engineering is involved, but the focus is not vulnerabilities, breaches, penetration testing, or AI safety. |
| 131 | What will Nvidia do now? | Humor | News | candidate | The episode is primarily a tech-industry news roundup, even though it uses satire and comedic presentation. Humor is a stylistic element rather than the main subject. |
| 132 | Building strong safety evaluations | AI and Software / Evals & Observability | AI and Software / Security & AI Safety | jev | The content is specifically about designing, validating, and reporting AI safety evaluations, including LLM graders and evaluation methodology, which directly matches Evals & Observability. Security & AI Safety is reasonable because the evaluations concern harmful model behavior, but it is less precise than the evaluation-focused topic. |
| 133 | Jensen Huang Is Out at Nvidia | News | AI and Software / AI News & Launches | jev | The content is primarily current-events reporting about Jensen Huang’s resignation, personal scandals, and political dynamics. It is not mainly about AI products, models, software, or an industry launch. |
| 134 | Nvidia just got caught with its pants down... | News | AI and Software / AI News & Launches | jev | The content is primarily current-events reporting about an alleged corporate, political, and espionage scandal involving Nvidia, not AI technology or an AI product launch. Nvidia’s role in the AI industry is contextual rather than the core subject. |
| 135 | The Real Reason Planes Stay in the Air | Lifestyle | Film and Video | jev | The content is a general science explainer about aerodynamic lift, not movies, TV, filmmaking, or video production. Since the taxonomy has no general science category, Lifestyle is the specified fallback when no more specific category fits. |
| 136 | Fable 5.2 Is really good and really expensive. So, when should you use it? | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Models, Training & Research | candidate | The content is primarily a capability, benchmark, and cost analysis of a specific AI model, which directly fits Models, Training & Research. Its discussion of enterprise ROI makes AI Strategy & Forward-Deployed reasonable, but secondary. |
| 137 | What Jensen Huang’s Potential Ouster Could Mean for A.I. | News | AI and Software / AI News & Launches | candidate | The report centers on leadership turmoil at Nvidia and its consequences for the AI industry, making AI and Software with AI News & Launches more specific than general News. News remains a reasonable broader classification because the immediate subject is a current corporate-governance scandal. |
| 138 | No pipeline, no second copy: Querying Amazon S3 from Elasticsearch with ES\|QL | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | The content is about Elasticsearch data federation, S3 integration, authentication, and zero-ETL data infrastructure, fitting Software Engineering & DevOps. It does not concern retrieval-augmented generation, search methodology, embeddings, or vector databases, so the Search, RAG & Vector DBs topic is not reasonable here. |
| 139 | Claude Fable 5.2 is a freak | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | jev | The content is a capability and benchmark analysis of a specific AI model, explicitly fitting Models, Training & Research. AI News & Launches is reasonable because it reviews a newly launched model, but the detailed testing makes A more precise. |
| 140 | São Paulo GP Driver Ratings | Lifestyle | News | candidate | The content is commentary and ratings about a recent Formula 1 event, so News is the closest available category. Lifestyle is only a fallback and does not describe sports analysis. |
| 141 | Pizza Pineapple Pineapple Pizza | Humor | Lifestyle | jev | The content uses a comedic persona and satirical commentary to mock the cultural conflict over pineapple pizza, so Humor best captures its primary purpose. Although food can fall under Lifestyle, this is not mainly food guidance or personal-life content. |
| 142 | Your Agent Hates Your CLI - Ayush Bhardwaj, Allos AI | AI and Software / MCP & Agent Interop | AI and Software / Agents & Harness Engineering | jev | The content specifically concerns designing CLIs as effective tools for agents, which is explicitly covered by MCP & Agent Interop. Agents & Harness Engineering is adjacent and reasonable, but less precise. |
| 143 | US vs China: Who Is Actually Winning The Chip War? (Jensen Huang Scandal) | News | AI and Software / AI News & Launches | candidate | The content reports on NVIDIA AI-chip access and its effects on AI development and companies, making AI and Software more specific than general News. AI News & Launches is reasonable because the piece is primarily industry reporting and commentary rather than a technical infrastructure deep-dive. |
| 144 | The Jensen Huang Affair | News | AI and Software / AI News & Launches | jev | The content is primarily current-affairs reporting about espionage, export policy, national security, and corporate governance, making News the stronger category. AI and Software is still reasonable because NVIDIA and consequences for the AI industry are central. |
| 145 | The Agents Were Fine. Everything Around Them Broke. - Joey Wang, Harvey | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The content centers on coding agents producing, validating, fixing, and merging pull requests at scale, making Coding Agents & Software Factories the more specific fit. Agents & Harness Engineering is still reasonable because much of the discussion concerns the surrounding agent platform, orchestration, and runtime infrastructure. |
| 146 | World Records That Will Never Be Broken | Humor | Film and Video | tie | The content is an informational list about world records, not primarily comedy and not about movies, TV, filmmaking, or video production. Lifestyle would be the taxonomy’s default fit. |
| 147 | Can AI Agents Beat Wall Street at Predicting Earnings? - Ashwin Paranjape, Samaya AI | AI and Software / Evals & Observability | AI and Software / Agents & Harness Engineering | jev | The content primarily evaluates financial agents against human baselines using controlled data access and quantitative metrics, making Evals & Observability the stronger fit. Agents & Harness Engineering is still reasonable because the point-in-time agent environment and its safeguards are a substantial part of the presentation. |
| 148 | Training Your Own Agent Models With RL Is Now Practical - Jason Mancuso, Modal | AI and Software / Models, Training & Research | AI and Software / Agents & Harness Engineering | jev | The content centers on training agent models with reinforcement learning, including GRPO, sampling, asynchronous distributed training, and weight updates, which fits Models, Training & Research more specifically. Agents and harnesses provide the application context and training inputs, so A remains reasonable but is less precise. |
| 149 | Why No One Agrees on What Their AI Tokens Cost - Pratyusha Duvvuri, Cisco | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Evals & Observability | candidate | The content centers on observability of AI token usage and costs through a dashboard, including spend attribution, trends, and forecasting, so Evals & Observability is the closer topic. AI Strategy & Forward-Deployed is reasonable because it addresses enterprise adoption, team usage, and financial management, but those are secondary to monitoring. |
| 150 | OpenAI's GPT-6.2 PREVIEW Is INSANE! BEATS Opus 5.5 & Fable 5.5? | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | jev | The content centers on capability testing and benchmark comparisons of a specific model, which directly fits Models, Training & Research. AI News & Launches is still reasonable because it reports on a rumored unreleased model and possible stealth rollout. |
| 151 | Engineering Agency out of the Happy Path — Matthew Jewkes, Standard Cybernetics | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Agents & Harness Engineering | candidate | The content primarily explains how an AI agent/automation system was engineered to handle errors, ambiguity, and exceptions outside the happy path, making Agents & Harness Engineering the closer topic. AI Strategy & Forward-Deployed is still reasonable because it is an enterprise implementation case study focused on operational impact. |
| 152 | I Let My Staff Upgrade the Office (They Almost Ruined It) | Lifestyle | Gadgets and Technology | jev | The content is primarily an office renovation and workplace makeover, making Lifestyle the better overall category. Gadgets and Technology remains reasonable because smart lighting, automation controls, and other physical tech products are prominent. |
| 153 | You Use AI Every Week. Voters Just Said Not In My Backyard. | News | AI and Software / Inference & GPU Infrastructure | candidate | The content focuses on the supply, construction, and market effects of AI data-center infrastructure constraints, which directly fits Inference & GPU Infrastructure. Although prompted by voting results, it is primarily AI infrastructure analysis rather than general current-events reporting. |
| 154 | Your Company Has No Model of Itself. Agents Can Build One - Joao Wenzel, Citadel Securitie | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | The content focuses specifically on building institutional memory and maintaining an evolving organizational context from multiple data sources, making Memory & Context Engineering the stronger topic. Agents & Harness Engineering is reasonable but less specific. |
| 155 | Did Claude Just Fix AI Overfitting? (OPAL) | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | candidate | The content primarily analyzes a model-training research technique for reducing overfitting, making Models, Training & Research the stronger topic. Coding Agents is also reasonable because Claude dynamically rewrites optimizer code during training, but that is the mechanism rather than the main subject. |
| 156 | Our reaction to Brazil GP qualifying | News | Film and Video | jev | The content recaps and comments on a current Formula 1 qualifying event, making News the best available category. Film and Video concerns movies, TV, filmmaking, or video production, not sports coverage delivered as a video. |
| 157 | Weekend game dev with an agent swarm | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The content focuses on coding agents collaboratively building and testing software, making Coding Agents & Software Factories the more specific topic. Agent orchestration is also central enough that A remains reasonable. |
| 158 | Adding Draw Steel NPC decisions with Jev | AI and Software / Evals & Observability | AI and Software / Agents & Harness Engineering | jev | The content primarily compares and evaluates two models on classification accuracy, latency, cost, false positives, and task-specific correctness, making Evals & Observability the stronger topic. Agents & Harness Engineering is reasonable because the classifier operates inside an NPC chatbot harness, but harness architecture is not the main focus. |
| 159 | How Agents Cut Hour-Long Data Checks to 5 Minutes - Amol Kapoor & Clifford Ressel, Nori Ag | AI and Software / Agents & Harness Engineering | AI and Software / AI Strategy & Forward-Deployed | candidate | The content is primarily an enterprise AI adoption case study showing agents transforming an asset manager’s data-validation workflow, fitting AI Strategy & Forward-Deployed. Agents & Harness Engineering is reasonable but weaker because the focus is business deployment and results, not agent architecture or harness design. |
| 160 | How to Remove Music from Your AI Videos (Easy Tutorial) | AI and Software / Generative Media | Film and Video | jev | The content centers on Meta’s AI-powered audio isolation tool as part of an AI-assisted video workflow, fitting Generative Media more specifically. Film and Video is still reasonable because the practical task is video post-production. |
| 161 | The New Cinematic AI Film Workflow (What Actually Works) | AI and Software / Generative Media | Film and Video | jev | The content is primarily a practical AI-generated filmmaking workflow centered on image/video generation tools, making AI and Software with Generative Media the most specific fit. Film and Video is reasonable but less precise because the taxonomy explicitly assigns AI filmmaking and creative workflows to Generative Media. |
| 162 | Your AI Agent Keeps Making the Same Mistakes - Sparsh Jain, CentralAgent AI | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | The content specifically focuses on experiential memory design, context limits, retrieval, updating, and forgetting for AI agents, which directly matches Memory & Context Engineering. Agents & Harness Engineering is broadly reasonable but less precise. |
| 163 | The Future of Video Production is Here! | AI and Software / Generative Media | Film and Video | jev | The content is primarily a tutorial and comparison of AI video-generation tools for producing realistic synthetic studio footage, which directly fits AI and Software / Generative Media. Video production is the use case, but Film and Video is less accurate than the taxonomy’s specific AI-media topic. |
| 164 | Don't Buy 3rd Party Ships! | News | Science Fiction and Fantasy | candidate | The content reports updates about Star Citizen, a science-fiction game, so the subject-specific Science Fiction and Fantasy category fits better than the broad News category. |
| 165 | TypeScript Got Ported To Rust... And It's 3x Faster Than Go | AI and Software / Coding Agents & Software Factories | AI and Software / Software Engineering & DevOps | candidate | The primary subject is a Rust implementation of the TypeScript compiler and its performance, making Software Engineering & DevOps the stronger topic. Coding Agents is still reasonable because AI-assisted porting is a substantial part of how the project was built. |
| 166 | No AI, No Search | News | AI and Software / AI News & Launches | candidate | The content is a tech-news roundup centered on software, AI products, browsers, cybersecurity, and hacking, so AI and Software is more specific than general News. The AI News & Launches topic is imperfect because several stories are non-AI, but it remains reasonable for this reporting-focused format. |
| 167 | Our Smaller Model Beat Opus on Finance Tasks - Alexander Shevchenko, Ramp | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Models, Training & Research | candidate | The content primarily presents applied AI research and technical results involving post-training, model performance, context compression, and agent swarms, making Models, Training & Research the stronger fit. AI Strategy & Forward-Deployed is still reasonable because it frames these systems as an application company’s production AI strategy. |
| 168 | Our 2026 Brazil GP predictions | Lifestyle | News | candidate | The content is current sports commentary and predictions about an upcoming Formula 1 race, making News the closest available category. It is not about personal life or general vlogging, so Lifestyle is unreasonable. |
| 169 | Anthropic’s business is insane | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI News & Launches | candidate | The content primarily reports and comments on Anthropic’s S-1 filing, financial growth, compute commitments, and competitive risks, fitting AI industry news and commentary. AI Strategy is plausible but less direct because the focus is Anthropic’s corporate finances rather than enterprise AI adoption or implementation strategy. |
| 170 | Without Caching, Your AI Agent Costs 10x More - George Cameron, Artificial Analysis | AI and Software / Inference & GPU Infrastructure | AI and Software / Agents & Harness Engineering | jev | The content primarily analyzes inference economics—token costs, prompt caching, and model selection—so Inference & GPU Infrastructure is the stronger topic. Agents & Harness Engineering is still reasonable because costs are framed around multi-step agent tasks. |
| 171 | The First Apex Predator on Land | History | Film and Video | jev | The content explores prehistoric life and a possible Permian extinction, making History the closest available category. Film and Video concerns film, television, or video production and criticism, not any subject merely presented as a video. |
| 172 | Mexico GP Driver Ratings | Lifestyle | News | candidate | The content analyzes a recent Formula 1 event, making News the closest available category for current-event reporting and commentary. It is not about personal life or other Lifestyle subjects. |
| 173 | Your AI Agents Shouldn't Care Where They Run - Nikhil Harithas, Factory | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | Although Droid is a coding agent, the content primarily covers agent runtime architecture, compute abstraction, identity, gateways, relays, snapshots, and sandboxes rather than AI-assisted coding workflows. Agents & Harness Engineering is therefore the more precise topic. |
| 174 | Time for a Rebrand | News | AI and Software / AI News & Launches | candidate | The content is a tech-news roundup dominated by AI and software stories, making AI and Software the more specific category. AI News & Launches is reasonable because the presentation emphasizes industry news and commentary rather than technical instruction. |
| 175 | Florida Learjet Crash - Second by Second 3D Replay with ATC audio \| God's Eye View | Visual Effects | News | candidate | The content primarily reports and reconstructs a recent real-world plane crash using flight data, ATC audio, and footage. The 3D reconstruction is the presentation method, not a discussion of visual-effects creation. |
| 176 | How our agent skills research, build, and test a complete Elastic integration | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | The content centers on AI agents producing and testing a software integration, making Coding Agents & Software Factories the more specific fit. Agents & Harness Engineering is also reasonable because the workflow uses coordinator and specialist-agent orchestration. |
| 177 | Debug a Slow Node.js App with OpenTelemetry, Elastic and AI | AI and Software / Software Engineering & DevOps | AI and Software / Evals & Observability | jev | The content primarily covers Node.js performance debugging, distributed tracing, OpenTelemetry, and Elastic monitoring, which fits Software Engineering & DevOps. It uses an AI agent for diagnosis but does not focus on evaluating or monitoring AI systems. |
| 178 | The Alien Bounty Hunter of Star Citizen | Humor | Science Fiction and Fantasy | jev | The science-fiction setting makes A reasonable, but the content’s primary purpose is comedic character roleplay and humorous gameplay, so Humor is the better label. |

## Every item

<details><summary>All 1000 items (Jev and Jina decision v1 (Elastic EIS) labelings, verdict, latency)</summary>

| # | Title | Type | Jev | Jina decision v1 (Elastic EIS) | Verdict | Jev ms | Jina decision v1 (Elastic EIS) ms |
|---|---|---|---|---|---|---|---|
| 1 | Our Agents Shipped 6,000 PRs. Now They Build Features — Alex Lebedev, PostHog | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 199 | 60 |
| 2 | Introducing Lyria 4 in Google Flow Music | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 232 | 106 |
| 3 | A more helpful creative agent in Google Flow | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 346 | 76 |
| 4 | Fyre and Doomsday | video | History | Film and Video | jev | 153 | 162 |
| 5 | Look at Me. I Am The ISP Now | video | Gadgets and Technology | Gadgets and Technology | same | 206 | 129 |
| 6 | Who Actually Runs a D&D Game? | video | Tabletop RPG | Tabletop RPG | same | 152 | 60 |
| 7 | I Tested ChatGPT's Skydive. What You Need to Know. | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 213 | 163 |
| 8 | Mothership Has a Ship Problem | video | Tabletop RPG | Tabletop RPG | same | 141 | 154 |
| 9 | Ideogram 4.6 & Ming Image 0.2 in ComfyUI \| 13 Design Workflows (Ep47) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 136 | 134 |
| 10 | GitHub's #1 Trending Repo Just Changed How To Make 3D Models | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 277 | 136 |
| 11 | Set up an Amazon S3 dataset in Kibana, with no JSON and no Dev Tools | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 154 | 186 |
| 12 | Every Tudor Black Bay in One Room - A Guide to the Current Collection | video | Gadgets and Technology | Lifestyle | jev | 144 | 130 |
| 13 | Why The AI Your Company Gave You Feels So Bad. | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 212 | 144 |
| 14 | Warning: This Pull Request Contains Graphic Content — Stephen Chin & Cassandra Chin | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 137 | 128 |
| 15 | The Toll of E.P.A. Rollbacks in One Texas Town | podcast_episode | News | News | same | 234 | 146 |
| 16 | What xQc Gets Right About AI | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 204 | 122 |
| 17 | DeepSeek V4.1 Flash is INSANE, OpenAI Skydive Solved Computer Use, Kling 4.5 & Grok 4.8! A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 145 | 150 |
| 18 | GPT 6.3 Astra just mogged everyone | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 1,066 | 142 |
| 19 | Our Most Worn Watches of the Year for 2026 (Over 40 Creators Featured) | video | Lifestyle | Lifestyle | same | 168 | 106 |
| 20 | What's With All The Outages? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 351 | 100 |
| 21 | Multiplayer Software Factories — Patrick Debois, Tessl | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 757 | 147 |
| 22 | OpenAI Just Dropped GPT-6.3 Astra Persistent Mode (What Each Level Unlocks) | video | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | 155 | 106 |
| 23 | I Cancelled Every Cloud Subscription | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 304 | 108 |
| 24 | Watergate: Nixon Realises He is Completely Screwed | video | History | History | same | 164 | 104 |
| 25 | Did GPT 6.3 Astra just save OpenAI? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 158 | 102 |
| 26 | I'm Begging You to Start This AI Business in 2027 | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 132 | 104 |
| 27 | DLL Search Order Hijacking Explained with a Real Attack on Our EDR | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 130 | 100 |
| 28 | The Creepiest Phone Calls Ever Recorded | video | History | Science Fiction and Fantasy | jev | 153 | 105 |
| 29 | IN subqueries break out of the WHERE clause in ES\|QL | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | 226 | 217 |
| 30 | Anthropic Just Set a Trap for Claude | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 1,189 | 114 |
| 31 | Nanbeige4.3-3B vs MiniCPM5-15B-A2.5B: Why the Smaller Model Is Slower | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 147 | 120 |
| 32 | Do it All with Devin — Charlie Meyer & Giovanni D'Antonio, Cognition | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 162 | 111 |
| 33 | Our reaction to Fred Vasseur leaving Ferrari | podcast_episode | News | News | same | 157 | 177 |
| 34 | SaaS is officially dead...1 prompt to make your own app stack | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 131 | 166 |
| 35 | How a Tiny Chip Became America’s Biggest Weapon | podcast_episode | News | AI and Software / Inference & GPU Infrastructure | jev | 182 | 98 |
| 36 | Ranking EVERY 2027 F1 circuit with Carlos Sainz | podcast_episode | Lifestyle | Lifestyle | same | 313 | 100 |
| 37 | Gemini 4 Krypton Will Be HUGE! GPT-6.5 Astra LEAKED?! Claude Opus Next & DeepSeek V5! AI N | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 156 | 99 |
| 38 | OK Go DEBUNK | video | Visual Effects | Visual Effects | same | 160 | 124 |
| 39 | Fitbit for watch collectors ⌚ | video | Gadgets and Technology | Gadgets and Technology | same | 147 | 82 |
| 40 | Dawn of War 4 Guide: Adeptus Mechanicus - Beginner Build Order & Basics | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 172 | 105 |
| 41 | Fitbit Air after 120 days: Done with watches! | video | Gadgets and Technology | Gadgets and Technology | same | 213 | 92 |
| 42 | Someone Built Claude Code, but for Hacking | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 293 | 99 |
| 43 | Answer the Call - Talking About PVP on Nyx 1 \| Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 162 | 99 |
| 44 | Nobody Knew Anthropic Was This Far Ahead | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 157 | 106 |
| 45 | Agentic Code Review with Omnigent — Elise Gonzales & Bradford Chang, Databricks | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 157 | 106 |
| 46 | How FAST Can You Go Until You DIE? | video | Science Fiction and Fantasy | Visual Effects | tie | 144 | 108 |
| 47 | You Can't Vibe Code Your Business Rules Into Lean | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 259 | 97 |
| 48 | Costco Knows Something I Don't | video | Gadgets and Technology | Gadgets and Technology | same | 177 | 110 |
| 49 | People Aren't Buying Luxury Watches, Here's Why | video | Lifestyle | Lifestyle | same | 139 | 106 |
| 50 | 15 Mind Blowing Ways to Use Claude in 2027 | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 138 | 93 |
| 51 | Insane GitHub Repos You Need To Use Right Now | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 136 | 108 |
| 52 | Anthropic: "Your CLAUDE.md Is Making Claude Worse" | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 140 | 95 |
| 53 | Keep the Harness, Own Your Inference — Francisco Javier Arceo, Baseten | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 144 | 102 |
| 54 | HARU-122B - Same Voice AI, 30x Bigger Brain | video | AI and Software / Voice AI | AI and Software / Voice AI | same | 175 | 144 |
| 55 | 2026 Was the Year of … | podcast_episode | News | News | same | 283 | 88 |
| 56 | Google Just Solved the Biggest Problem With AI Images | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 128 | 85 |
| 57 | GPT-6.3 Astra vs Claude Fable 5.2: We Finally Have a New KING? (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 166 | 92 |
| 58 | GPT 6.3 Astra, HappyWan, Nano Banana 3, Vidu S3, ACE Music: AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 160 | 111 |
| 59 | AI Just Turned Learning Into a Video Game | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 147 | 130 |
| 60 | Every Type of Jacket Explained | video | Lifestyle | Lifestyle | same | 118 | 107 |
| 61 | Our Most Worn Watches of the Year for 2026 (Over 40 Creators Featured) | video | Lifestyle | Gadgets and Technology | candidate | 225 | 171 |
| 62 | I Abruptly Stopped Drinking Caffeine And This Happened | video | Lifestyle | Lifestyle | same | 193 | 140 |
| 63 | What It Takes to Run a Company on Agent Swarms — Karan Vaidya, Composio | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 140 | 105 |
| 64 | I’ve Seen the Future and the Future is GOOD | video | AI and Software / Automation & No-Code AI | AI and Software / Agents & Harness Engineering | candidate | 225 | 108 |
| 65 | VFX Artists React to Bad & Great CGi 254 ft. Kane Parsons | video | Visual Effects | Visual Effects | same | 225 | 106 |
| 66 | 100x Engineer: The Claude Code Skill That Sounds Too Good to Be True | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 237 | 104 |
| 67 | 5 Controversial Things That Have Made My Life Better | video | Lifestyle | Lifestyle | same | 184 | 87 |
| 68 | Earning Autonomy: From Missions to Workstreams — Luke Alvoeiro, Factory | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 167 | 105 |
| 69 | Squadron 42 Skipped The Game Awards \| It Probably Shouldn't Have | video | Science Fiction and Fantasy | News | candidate | 137 | 88 |
| 70 | Don't fly a Reclaimer solo until you watch this! Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 114 | 103 |
| 71 | Horu - This Space Empire Game Could Change Everything! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 144 | 91 |
| 72 | Sarah Huckabee Sanders Says MAGA Isn’t Dead | podcast_episode | News | News | same | 177 | 99 |
| 73 | Touring the Smart Homes of my Enemies + BIG NEWS | video | Gadgets and Technology | Gadgets and Technology | same | 177 | 98 |
| 74 | Why Random Numbers In Code Are Impossible | video | AI and Software / Security & AI Safety | AI and Software / Software Engineering & DevOps | candidate | 132 | 103 |
| 75 | Submit to Verification. | video | News | News | same | 193 | 112 |
| 76 | Nvidia's Driver Is Open Source Now (Sort Of) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 179 | 108 |
| 77 | I Tested GPT-6.3 Astra. What You Need to Know. | video | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | jev | 142 | 111 |
| 78 | 433 - Decagone (Preview) | podcast_episode | Tabletop RPG | Tabletop RPG | same | 150 | 111 |
| 79 | I tested Google's Gemini AI glasses. It got weird | video | Gadgets and Technology | Gadgets and Technology | same | 115 | 102 |
| 80 | I Went Viral for Driving Coast-to-Coast. This Is the Real Story Since | video | Lifestyle | AI and Software / Robotics & Physical AI | candidate | 130 | 105 |
| 81 | Star Citizen...A Game For 30+ Year Olds | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 164 | 129 |
| 82 | Elite Dangerous Is 12 Years Old and REFUSES to Die | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 174 | 125 |
| 83 | Introducing Point to Point \| Rivian | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 159 | 101 |
| 84 | OpenAI Is So Back | video | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | jev | 201 | 131 |
| 85 | GPT-6.3 Astra is on ANOTHER LEVEL! OpenAI's Best AI Model! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | jev | 157 | 139 |
| 86 | Forget AGI. You're Surrounded by Low-Hanging Fruit — Lucas Meijer | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 154 | 106 |
| 87 | I Became a Gunner for an Ace Pilot in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 156 | 106 |
| 88 | wtf is Unhobbling & why your agent harness is holding Claude back | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | 150 | 106 |
| 89 | Midjourney V9 Stuns, Nano Banana 3 & a FREE AI Video Fix! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 158 | 101 |
| 90 | The company that guards your secrets just lost its own... | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 155 | 108 |
| 91 | I Found the Cheapest RAM (It's a scam) | video | Gadgets and Technology | Gadgets and Technology | same | 144 | 110 |
| 92 | 3 Brand New Claude Features - Explore, Profiles, and Apps | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 216 | 105 |
| 93 | O Block, 5 Years Later | video | News | Film and Video | jev | 134 | 100 |
| 94 | PromQL in Elasticsearch: Vector matching, label_replace, and 9 more functions | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 206 | 353 |
| 95 | Andor is the Star Wars campaign I’ve always wanted | video | Tabletop RPG | Tabletop RPG | same | 303 | 148 |
| 96 | Harvest now, decrypt never: Post-quantum TLS is on by default in Elasticsearch | article | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 202 | 135 |
| 97 | Is Motorola ACTUALLY Back? | video | Gadgets and Technology | Gadgets and Technology | same | 165 | 111 |
| 98 | This Tiny Line of Code Crashes Computers in Seconds | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 148 | 108 |
| 99 | Emberverse and the Pre-Technological Mind | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 298 | 162 |
| 100 | Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 196 | 101 |
| 101 | Laravel did what? | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 149 | 119 |
| 102 | The Chips at the Center of Everything | podcast_episode | News | Gadgets and Technology | jev | 965 | 163 |
| 103 | The Supreme Court Weighs In on Third-Country Deportations | podcast_episode | News | News | same | 163 | 96 |
| 104 | Claude Model 7 + Anthropic RSI, GPT-6.3 Astra TODAY! & Superintelligence by 2028! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 188 | 162 |
| 105 | Orca Bots: Always-On AI Bots on Your Own Machine | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 150 | 143 |
| 106 | Skaldova Season 2 - Ep. 9: The Night That Won't End | podcast_episode | Tabletop RPG | Tabletop RPG | same | 139 | 109 |
| 107 | Master 97% of Claude Duet in Under 23 Minutes | video | AI and Software / Automation & No-Code AI | AI and Software / Agents & Harness Engineering | jev | 303 | 120 |
| 108 | New FREE local "Nanobanana" is here. 4K + precise editing | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 172 | 140 |
| 109 | Nano Banana 3 Is Here, And It's a Beast! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 126 | 136 |
| 110 | What Your AI Doesn't Know: The Latest Trends in Agent Searches — Jeffrey Pinner, Exa | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 316 | 101 |
| 111 | This profession reveals a lot about the state of the galaxy... | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 154 | 100 |
| 112 | Watergate: The Most Unnecessary Break-in in Political History | video | History | History | same | 177 | 124 |
| 113 | Anthropic Engineer Just Released A New Way Of Using Claude Code | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 199 | 138 |
| 114 | My New TV is a SCAM | video | Gadgets and Technology | Gadgets and Technology | same | 202 | 109 |
| 115 | ComfyUI Load Image Explained: Mask Editor, Masks and Load Images from Folder | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 157 | 100 |
| 116 | Every Proof That Kills Encryption, Ranked | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 141 | 101 |
| 117 | How to Make AI Video Look Like a Real Movie (HappyWan Breakdown) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 167 | 100 |
| 118 | One ES\|QL command, zero reindexing: Vector search on data Elasticsearch never embedded | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 127 | 203 |
| 119 | Your Boss Wants An AI Swarm Because Anthropic Used 16 Agents To Build A Compiler. Now What | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 338 | 121 |
| 120 | Building a Safe Software Factory — Andrew Finch, Sonar | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 184 | 112 |
| 121 | From Schumer to A.O.C.: The Democrats’ Generational Shift | podcast_episode | News | News | same | 185 | 127 |
| 122 | GPT-6.3 Astra TODAY!?, Gemini 4 Gallium, DeepSeek V5 Incoming, & Claude Sonnet 5.6! AI NEW | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 150 | 134 |
| 123 | NASAs Insane Rules for Code That Can't Crash | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 183 | 104 |
| 124 | Reacting to our 2026 F1 Championship table predictions | podcast_episode | Lifestyle | News | candidate | 144 | 100 |
| 125 | Delete Your Prompts | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 319 | 110 |
| 126 | Nice One, Microsoft | video | News | AI and Software / AI News & Launches | candidate | 186 | 109 |
| 127 | Why Every Influencer Is Suddenly Going Broke At The Same Time | video | News | AI and Software / AI News & Launches | jev | 199 | 86 |
| 128 | Members Only Videos are a HUGE Problem on YouTube | video | Film and Video | AI and Software / Software Engineering & DevOps | jev | 152 | 103 |
| 129 | The 10 Most Embarrassing Open Issues on GitHub | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 124 | 102 |
| 130 | Claude just claimed 8 more unsolved Math problems... | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 202 | 106 |
| 131 | 🚨🚨 Building A Game That Is Out Of This World 🚨🚨 #ad | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 138 | 107 |
| 132 | I Tested Rivian’s New Self-Driving...Did They Finally Do It? | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 139 | 101 |
| 133 | Stop Rambling: The 3-2-1 Speaking Trick That Makes You Sound Like A CEO | video | Lifestyle | Lifestyle | same | 234 | 102 |
| 134 | I Tried Rivian's Point to Point Autonomy: Here's What Happened | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 129 | 103 |
| 135 | Rivian Gave me Access to Their Self Driving - It’s Impressive | video | AI and Software / Robotics & Physical AI | Gadgets and Technology | jev | 121 | 103 |
| 136 | My First Rivian Point To Point Ride! Incredible Progress Shown On The Hardest Route I Coul | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 164 | 129 |
| 137 | all "Political Debate" content is just this... | video | Humor | Humor | same | 146 | 125 |
| 138 | AFK Engineering (Part 3): Gemini Audio & Live API — Thor Schaeff, Google DeepMind | video | AI and Software / Voice AI | AI and Software / Voice AI | same | 155 | 115 |
| 139 | Vietnam: How Nixon’s Dirty Tricks Sabotaged Peace in 1968 | video | History | History | same | 134 | 99 |
| 140 | AFK Engineering (Part 2): Gemini Managed Agents — Philipp Schmid, Google DeepMind | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | 222 | 145 |
| 141 | Claude Just Released the New Rules of How to Prompt it | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 138 | 133 |
| 142 | AI ruined google docs. I removed it. | video | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | jev | 170 | 142 |
| 143 | Claude Fable 5.2 Changed Motion Graphics Forever | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 122 | 142 |
| 144 | Elasticsearch ES\|QL HIGHLIGHT: One query to mark them all | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 198 | 140 |
| 145 | AI Motion Graphics Showdown: Claude vs Gemini vs ChatGPT | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 150 | 100 |
| 146 | Fall of Atlantis - RPG Review | video | Tabletop RPG | Tabletop RPG | same | 205 | 142 |
| 147 | Google Just Turned Human Cells Into Tokens (CellGemma) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 136 | 92 |
| 148 | AFK Engineering (Part 1): From Terminal to Remote Agents — Ivan Leo, Google DeepMind | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 134 | 97 |
| 149 | Jess Lanzillo on D&D and White Wolf! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 222 | 103 |
| 150 | #271. Critical Role LIVE ACTION Movie! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 134 | 101 |
| 151 | Inside the Freakout Over Encryption | podcast_episode | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 130 | 97 |
| 152 | Claude Opera 5.6 LEAK? GPT-6.3 Astra Incoming, Nano Banana 3 & Gemini 4 Krypton! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 121 | 100 |
| 153 | AI Is Already Editing YouTube Videos | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 215 | 135 |
| 154 | Nano Banana 3 + Claude PRINTS the Most Beautiful Web Designs | video | AI and Software / Generative Media | AI and Software / Automation & No-Code AI | jev | 130 | 138 |
| 155 | Music Assistant is WAY More Powerful Than I Thought! | video | AI and Software / Automation & No-Code AI | AI and Software / Software Engineering & DevOps | candidate | 140 | 112 |
| 156 | I tested EVERY single IP KVM | video | Gadgets and Technology | Gadgets and Technology | same | 140 | 105 |
| 157 | One Switch To Rule Them All? TESmart 8K KVM Review (Long Term Test Review) | video | Gadgets and Technology | Gadgets and Technology | same | 151 | 102 |
| 158 | The Real Reason RAM Is So Expensive Right Now | video | Gadgets and Technology | Gadgets and Technology | same | 164 | 102 |
| 159 | Build Your Own Agent Harness with eve and Vercel — Owen Kephart, Vercel | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 186 | 104 |
| 160 | Giving My Kids the ONLY Affordable PC Upgrade | video | Gadgets and Technology | Gadgets and Technology | same | 167 | 111 |
| 161 | Here's why the OSR is unstoppable | video | Tabletop RPG | Tabletop RPG | same | 132 | 103 |
| 162 | Can you light a fire with moonlight? | video | Humor | Humor | same | 158 | 102 |
| 163 | The Mark of Caine | video | Film and Video | Film and Video | same | 154 | 101 |
| 164 | Is Your Fleet Ready for Ground Vehicle Play in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 180 | 109 |
| 165 | 2026 was freakin nuts for D&D | video | Tabletop RPG | Tabletop RPG | same | 151 | 122 |
| 166 | Bringing Nano Banana 3 to Google Flow | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 165 | 99 |
| 167 | Abu Dhabi GP Driver Ratings | podcast_episode | Lifestyle | News | jev | 151 | 102 |
| 168 | This RPG Makes D&D's Magic Look Like Childs Play | video | Tabletop RPG | Tabletop RPG | same | 152 | 102 |
| 169 | 900 Free 3D Models in ComfyUI \| Turn Clay into Realistic Images (Ep46) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 142 | 101 |
| 170 | The 10 AI Skills That Will Create Millionaires in 2027 | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 130 | 108 |
| 171 | Teaching an agent to dream: The four memory APIs in Elastic Context Engine | article | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 164 | 108 |
| 172 | Elastic nightshift AI SRE: from alert to root cause and fix | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 205 | 139 |
| 173 | Who Survived the Great Dying – and Why | video | History | History | same | 183 | 129 |
| 174 | 7 AI Predictions For 2027 (And Why You Can Stop Chasing Every Release) | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 230 | 92 |
| 175 | Google's New Way Of Designing With AI Is Actually Insane | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 140 | 100 |
| 176 | Welcome to Age of Dragons! | video | Tabletop RPG | Tabletop RPG | same | 168 | 102 |
| 177 | I Tested IBM’s Free Docling V2 Models on 110 Pages | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 139 | 107 |
| 178 | The Rise of the Agent Workforce: Rethinking Agent Infrastructure — Ankit Mathur, Databrick | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 144 | 108 |
| 179 | A Rare Microsoft Win | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 150 | 102 |
| 180 | The Gen Z Car Hack: Buy in Texas, Pay $800 to Ship It, and Skip the Dealer Markup \| Networ | video | Lifestyle | Lifestyle | same | 139 | 102 |
| 181 | 10 Fitbit Air Features You NEED To Know! | video | Gadgets and Technology | Gadgets and Technology | same | 166 | 102 |
| 182 | iPhone Duo: After the Hype, Is It STILL Worth It? | video | Gadgets and Technology | Gadgets and Technology | same | 141 | 100 |
| 183 | Sold My 2022 Rivian R1T Quad to Carvana!! Best Truck Ever @Rivian #rivian #r1t | video | Gadgets and Technology | Gadgets and Technology | same | 209 | 140 |
| 184 | Divinity Is Trying To Top Baldurs Gate 3 - Luke Reacts | video | Tabletop RPG | Tabletop RPG | same | 141 | 122 |
| 185 | I Stopped Wearing The Apple Watch (Here's What Happened) | video | Gadgets and Technology | Gadgets and Technology | same | 181 | 147 |
| 186 | The Secret Money Behind Trump’s D.C. Makeover | podcast_episode | News | News | same | 170 | 160 |
| 187 | HappyWan: The Best AI Video Model Yet? 45 Seconds, Sound & Dialogue in ONE Generation! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 228 | 188 |
| 188 | Episode 46 \| Jenny White \| Strategic Account Director at Televerde | podcast_episode | Lifestyle | AI and Software / AI Strategy & Forward-Deployed | jev | 131 | 104 |
| 189 | Photo to Searchable Text in One Request: jina-ocr-v1 on Elastic | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 199 | 154 |
| 190 | They’re finally doing it | video | News | AI and Software / AI News & Launches | jev | 194 | 150 |
| 191 | Blackwatch Command - Total War Meets Stellaris in Space! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 173 | 142 |
| 192 | I Asked Reddit What They Wanted to Know About Car Dealers | video | Lifestyle | Lifestyle | same | 169 | 127 |
| 193 | One Planet Cost Me 12 Ships \| Total War in Space Meets Empire at War \| Blackwatch Command  | video | Science Fiction and Fantasy | Tabletop RPG | jev | 146 | 136 |
| 194 | Why Battle For Middle Earth Is Better Than Ever In 2026 (Lord of the Rings RTS) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 186 | 149 |
| 195 | Doug DeMuro Thinks The Rivian R2 is the Best EV Ever? | video | Lifestyle | News | candidate | 130 | 101 |
| 196 | 10 Incredible New RTS Mods You Need to Try! | video | Lifestyle | Film and Video | jev | 140 | 106 |
| 197 | You're Not Behind: Why Everyone SEEMS To Have More Money Than You | video | Lifestyle | Lifestyle | same | 130 | 145 |
| 198 | Seth Green explains the hilarious "Mara Jade" George Lucas freak-out video! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 177 | 247 |
| 199 | PHP's biggest defender just rebuilt his life's work in Rust... | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 128 | 109 |
| 200 | I deleted 90% of my harness (And It Got Better) — Philipp Schmid, Google DeepMind | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 138 | 104 |
| 201 | HappyWan is 2.5x Cheaper Then Seedance 2.5 - Is It Better? | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 238 | 125 |
| 202 | Your Friend’s Parents Are Paying For Their Stuff | video | Lifestyle | Lifestyle | same | 162 | 98 |
| 203 | Car Dealerships Are Finally Facing the Consequences | video | News | News | same | 153 | 104 |
| 204 | How Elasticsearch ES\|QL queries files on S3 without indexing | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 301 | 104 |
| 205 | Pomelli can now turn your photos and video clips into short promo videos. | article | AI and Software / Generative Media | AI and Software / AI News & Launches | candidate | 125 | 105 |
| 206 | The World's First 4K Monitor Was INSANE | video | Gadgets and Technology | Gadgets and Technology | same | 191 | 109 |
| 207 | The Darién Gap: The Deadliest Jungle On Earth | video | News | History | jev | 182 | 100 |
| 208 | The Wildest AI Film Trailer You'll See Today: Terminator Dragon (HappyWan) | video | Science Fiction and Fantasy | AI and Software / Generative Media | jev | 138 | 102 |
| 209 | A Comprehensive Guide to the Tudor Black Bay In Switzerland - Over 20 Watches Discussed | video | Lifestyle | Lifestyle | same | 138 | 106 |
| 210 | Define Kibana data views and Discover sessions as code, and ship them through CI/CD | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 136 | 103 |
| 211 | AI Filmmaker Explains: AI Video Is the Biggest Opportunity of 2027 | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 146 | 105 |
| 212 | One Rule, One Throwaway Skill: Agent Migrations with ast-grep — Justin Poehnelt, Helen’s F | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 230 | 99 |
| 213 | Star Citizen Still Sabotages Its Own Most Amazing Moments (Ft. For Science) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 128 | 106 |
| 214 | El Niño Is Here, and It’s Brutal | podcast_episode | News | News | same | 157 | 100 |
| 215 | GPT-6.3 Astra HUGE Leak, DeepSeek V5 Incoming, Gemini 4 Max & NEW Gemini Pixelbots! AI NEW | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 144 | 94 |
| 216 | Claude Code Can Now "Watch" Videos... But There's a Catch | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 149 | 102 |
| 217 | Is Motorola... Back? | video | Gadgets and Technology | Gadgets and Technology | same | 159 | 104 |
| 218 | Machine Trust — CJ Avilla, Anthropic | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 185 | 114 |
| 219 | Abu Dhabi GP Race Review | podcast_episode | News | Film and Video | jev | 232 | 103 |
| 220 | Answer the Call - Talking Ground Vehicles in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 166 | 106 |
| 221 | How Nixon’s Paranoia Paved the Road to Watergate | video | History | History | same | 129 | 101 |
| 222 | I Invented an Instrument That PLAYS the WIND! | video | Gadgets and Technology | Gadgets and Technology | same | 167 | 181 |
| 223 | What really happens in a projector factory… | video | Gadgets and Technology | Gadgets and Technology | same | 222 | 101 |
| 224 | Leopold Aschenbrenner's 2027 Predictions Miss How Companies Actually Change. | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 148 | 110 |
| 225 | Tesla Owner Drives the 2027 BMW X5 - This Ruined Me | video | Lifestyle | Gadgets and Technology | candidate | 184 | 176 |
| 226 | Once in a Lifetime // Talking Heads // POMPLAMOOSE | video | Film and Video | Film and Video | same | 140 | 102 |
| 227 | How NPCs see players doing speedruns: | video | Humor | Humor | same | 132 | 126 |
| 228 | The Sunday Drive Ep. 1 - Rivian Autonomy and AI Day | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 201 | 148 |
| 229 | I Investigated The Weight Loss Drug Epidemic | video | Lifestyle | Lifestyle | same | 189 | 141 |
| 230 | This 22 MB AI Can See Everything! (Mirage) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 147 | 107 |
| 231 | Cursor Engineer's Fastest Growing Repo Is The Best Claude Code System | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 169 | 106 |
| 232 | This "wizard" thinks he ISN’T getting the death penalty. | video | Humor | Humor | same | 158 | 102 |
| 233 | RJ Scaringe: Self-Driving Cars, Next 10 years Changes EVERYTHING, Robots, AI impacts Socie | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 136 | 91 |
| 234 | How This Movie Erased Rome for 36 Years | video | Film and Video | Film and Video | same | 149 | 108 |
| 235 | RivianOS 2 \| Rivian | video | AI and Software / AI News & Launches | AI and Software / Robotics & Physical AI | jev | 145 | 101 |
| 236 | Atlas VTT \| Free, Open-Source Virtual Tabletop Inside Obsidian (Open Beta Trailer) | video | Tabletop RPG | Tabletop RPG | same | 154 | 112 |
| 237 | Scaling charging for R2 and beyond \| Rivian Adventure Network | video | Gadgets and Technology | Gadgets and Technology | same | 131 | 104 |
| 238 | The Silmarillion in 30(ish) Minutes | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 257 | 103 |
| 239 | The 100-Year Plan to Transform Scotland | video | News | Lifestyle | candidate | 154 | 279 |
| 240 | What HIMYM Understands About Being Lonely That Nobody Else Does | video | Film and Video | Film and Video | same | 117 | 180 |
| 241 | Could a Victorian Child Survive Taco Bell? | video | Humor | Humor | same | 136 | 101 |
| 242 | The Problem with the Naboo Starfighter in the Phantom Menace | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 129 | 119 |
| 243 | This is the actual SIZE of the BUILDING from FICTION! 😱🤯(3D Comparison) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 177 | 140 |
| 244 | Everything We Knew About T. Rex Is Wrong | video | History | History | same | 171 | 103 |
| 245 | Inference Engineering for Coding Agents — Philip Kiely, Baseten | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Coding Agents & Software Factories | jev | 149 | 132 |
| 246 | Unlimited SVG - OCR Learns to Draw | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 141 | 185 |
| 247 | Scalpers Are Finally Losing Everything | video | News | News | same | 155 | 96 |
| 248 | The End of the Cybertruck, a Culture War on Wheels | podcast_episode | News | Gadgets and Technology | candidate | 117 | 104 |
| 249 | Gemini 4 Cobalt & Gluon, Claude Sonnet 5.6 Next Week, Anthropic Model 5 & Grok 4.8! AI NEW | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 248 | 115 |
| 250 | Dario is at it again... | video | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | candidate | 376 | 257 |
| 251 | Cryptography crisis, exotic spheres, Minimax M4, Qwen4 35B, Gemini 4 Live: AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 148 | 114 |
| 252 | Docker made a VM?? (Docker Sandboxes) | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 147 | 112 |
| 253 | The Empire Strikes Back Is NOT the Movie You Remember | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 314 | 145 |
| 254 | Things I Didn't Know About Money Until I Married a CFP | video | Lifestyle | Lifestyle | same | 366 | 164 |
| 255 | 61 Simple Things Everyone Should Have in Their Home | video | Lifestyle | Lifestyle | same | 349 | 224 |
| 256 | A Field Guide to Agent Shapes: From Long-Horizon to Open-Ended — Yacine Mahdid, Datadom | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 278 | 254 |
| 257 | This AI Operating System Is Smaller Than This Thumbnail (llm.asm) | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 382 | 257 |
| 258 | AI News: One of the Wildest Weeks of the Year | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 365 | 212 |
| 259 | Reaction to Abu Dhabi GP qualifying | podcast_episode | News | Film and Video | jev | 281 | 204 |
| 260 | VFX Artists React to Bad & Great CGi 253 ft. Lorne Peterson | video | Visual Effects | Visual Effects | same | 279 | 246 |
| 261 | Your CPU has a COOLER BUILT IN | video | Gadgets and Technology | Gadgets and Technology | same | 259 | 266 |
| 262 | We Tested the 115" TV Built for Millionaires | video | Gadgets and Technology | Gadgets and Technology | same | 389 | 179 |
| 263 | Why the Palm Springs Housing Market Crashed | video | Lifestyle | Lifestyle | same | 262 | 161 |
| 264 | Under 40 Hours! Porsche Taycan Cannonball Run - Pushing For The NY To LA Electric Record | video | Lifestyle | Gadgets and Technology | candidate | 268 | 262 |
| 265 | "Broke From Gooning!" Caleb Hammer Exposes The Purchases Destroying This Generation│Jack N | video | Lifestyle | Lifestyle | same | 224 | 160 |
| 266 | No Wonder He Played Villains So Well... | video | Film and Video | Film and Video | same | 260 | 98 |
| 267 | Jack Black Explains Why He Stormed Off The Set Of “Tropic Thunder” \| Conan O'Brien Needs A | video | Humor | Humor | same | 179 | 198 |
| 268 | SpaceX Engineer Explains: The New Rules of Building With AI | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 402 | 124 |
| 269 | The Rivian R2 After 5000 Miles - A Frustratingly Good Car | video | Gadgets and Technology | Gadgets and Technology | same | 491 | 159 |
| 270 | MKBHD Reviews My Cars \| Garage Reveal | video | Lifestyle | Lifestyle | same | 365 | 113 |
| 271 | Why Ramsey Would NEVER Hire Caleb Hammer \| George Kamel | video | Lifestyle | Lifestyle | same | 131 | 101 |
| 272 | Judgement Is the Last Job — Ishaan Dey, Google DeepMind | video | AI and Software / Agents & Harness Engineering | AI and Software / AI Strategy & Forward-Deployed | candidate | 133 | 98 |
| 273 | Star Citizen is Finally Introducing a "Long Lost" Feature From 8 Years Ago | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 171 | 103 |
| 274 | I Just Bought 10,000 Shares of Rivian. Here’s Why I’m Not THAT Crazy | video | Lifestyle | News | jev | 107 | 90 |
| 275 | Ladybird Is Here... And It's Not Another Chrome Clone | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 121 | 100 |
| 276 | The 2 GREATEST D&D Adventures From EVERY Edition! | video | Tabletop RPG | Tabletop RPG | same | 186 | 99 |
| 277 | Overloaded by Slop \|\| CheckPoint 656 | video | News | News | same | 203 | 116 |
| 278 | Plug-in Solar Is Insane. | video | Gadgets and Technology | Gadgets and Technology | same | 165 | 105 |
| 279 | Anvil Liberator Review \| Star Citizen 4.10 4K Gameplay | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 139 | 100 |
| 280 | I Rewatched Disney’s Star Wars It’s Worse Than You Remember | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 170 | 100 |
| 281 | I hacked Alexa!!! NO MORE ADs | video | AI and Software / Automation & No-Code AI | Gadgets and Technology | candidate | 122 | 100 |
| 282 | Jesse Eisenberg Is Trying to Be Good, but Fame Keeps Getting in the Way | podcast_episode | Lifestyle | Film and Video | jev | 161 | 109 |
| 283 | MiniMax M4 is INSANE! Powerful, Fast & Cheap! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 161 | 118 |
| 284 | VFX Artists React to Bad & Great CGi 253 ft. Lorne Peterson [EXTENDED] | video | Visual Effects | Visual Effects | same | 130 | 129 |
| 285 | Uh... Is Encryption Broken Now? | video | News | AI and Software / Security & AI Safety | candidate | 148 | 164 |
| 286 | UPDATED: The New Job of the Data Team Is Providing Context to AI — George Fraser, Fivetran | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 148 | 98 |
| 287 | AI Agents Are Reverse-Engineering Apps. This Tool Fights Back (BLA) | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 162 | 98 |
| 288 | 432 - World of Warcraft Gameplay Expansion | podcast_episode | Tabletop RPG | Tabletop RPG | same | 184 | 159 |
| 289 | The Future of Bounty Hunting in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 172 | 145 |
| 290 | Stop Prompting, Start Delegating — Ross Cefalu & Dex Horthy, Factory | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 190 | 136 |
| 291 | SaltEMike Reacts to Star Citizen \| Behind the Ships: Ground Vehicles in Alpha 5.0 | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 136 | 137 |
| 292 | Purging The Witch Wood of Godless Horrors \| BODYCAM | video | Science Fiction and Fantasy | Film and Video | jev | 138 | 101 |
| 293 | This Is The Only Claude Code Tutorial You Ever Need | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 146 | 121 |
| 294 | Reaction to Abu Dhabi GP practice | podcast_episode | News | Film and Video | jev | 158 | 120 |
| 295 | I tried Amazon's new open-weight model... can it beat China? | video | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | jev | 300 | 190 |
| 296 | Claude + Blender Got Even Better for Making AI Videos (NEW Method) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 140 | 98 |
| 297 | Portal 2's Source Code Leaked (and it's hilarious) | video | Humor | AI and Software / Software Engineering & DevOps | jev | 298 | 223 |
| 298 | The Star Wars RPG That Helped Build the Galaxy Is Back — for Free | video | Tabletop RPG | Tabletop RPG | same | 412 | 186 |
| 299 | These FREE AI Tools are INSANE \| FREE & LOCAL #1 | video | AI and Software / Generative Media | AI and Software / AI News & Launches | jev | 244 | 103 |
| 300 | Enhance in Kibana: Review and restyle an existing dashboard with one click | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 307 | 149 |
| 301 | Musings about the Muse Charm | video | Gadgets and Technology | Gadgets and Technology | same | 344 | 188 |
| 302 | Could AI Actually Wipe Out Humanity? Here's Why I Don't Think So. | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 368 | 145 |
| 303 | Fighting Slop — Ankit Jain, Aviator | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 309 | 171 |
| 304 | A Look Back on The Force Awakens | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 151 | 104 |
| 305 | Google stop banning People | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 138 | 103 |
| 306 | SambaNova - Optimizing Your Latency Budget | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 146 | 106 |
| 307 | 39 Essential Claude Code Tricks in Just 17 Minutes | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 158 | 100 |
| 308 | Can A.I. Help You Get a Second Date? | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 176 | 98 |
| 309 | The Public Interrogation of Jensen Huang | podcast_episode | News | News | same | 128 | 101 |
| 310 | Qwen 4 35B IS THE BEST Local AI Model Yet! Basically Opus Locally! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 137 | 101 |
| 311 | What the Hell Is Going On With Tech? | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 129 | 102 |
| 312 | Skaldova Season 2 - Ep. 8: The Neverending Fey Yonder | podcast_episode | Tabletop RPG | Tabletop RPG | same | 180 | 99 |
| 313 | Everything You Need to Know About the “Emergency” AI Situation | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 176 | 102 |
| 314 | Should This Merge? — Itamar Friedman, Qodo | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 151 | 100 |
| 315 | Writing Just One Function In Rust (Huge Performance Gains) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 120 | 85 |
| 316 | The latest AI news we announced in November 2026 | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 155 | 105 |
| 317 | The Strange History of the Dodo | video | History | History | same | 176 | 139 |
| 318 | Try Pillowfort, an experimental game creation tool built with game creators | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 162 | 107 |
| 319 | Who Tries to SKIP a Free $5000 Upgrade?? - AMD $5000 Ultimate Tech Upgrade | video | Gadgets and Technology | Gadgets and Technology | same | 163 | 151 |
| 320 | Gods Don't Give Gifts - Official Trailer 2 (2026) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 232 | 102 |
| 321 | ComfyUI Save Image Explained: Preview Image, Output Folder and Metadata | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 127 | 104 |
| 322 | Ctrl + Z comes to Kibana dashboards: 100 steps of undo, plus multilayer ES\|QL charts | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 156 | 98 |
| 323 | I Built a Fully Local JARVIS That Runs My Software Factory (Here's How) | video | AI and Software / Voice AI | AI and Software / Voice AI | same | 170 | 123 |
| 324 | 8 Tech Giants Say Change Encryption ASAP | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 302 | 136 |
| 325 | AI Just Changed the Rules of the Internet. | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 127 | 129 |
| 326 | What Will You Build When AI Is 10x Faster? — Natalie Serrino, Gimlet Labs | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 129 | 127 |
| 327 | Build a Coding Agent Harness From an Empty Loop — Tejas Kumar, IBM | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | 172 | 162 |
| 328 | The Woman at the Center of the Nvidia Spy Saga | podcast_episode | News | News | same | 172 | 121 |
| 329 | NixOS 26.11 released | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 274 | 115 |
| 330 | Gemini 5 Preview HUGE Leak, MiniMax M4, NEW Claude Opus & Sonnet Next Checkpoint! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 161 | 105 |
| 331 | Quantum Safe Encryption Is Accidentally Breaking Government Censors | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 175 | 202 |
| 332 | Oh he admitted it | video | News | News | same | 160 | 155 |
| 333 | From Filesystems to Databases — Joe Zein, Soal Labs | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 183 | 152 |
| 334 | The App Era Is Ending. Even Salesforce Says You Might Never Need To Log In Again. | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 228 | 134 |
| 335 | ByteDance Drops Seedance VR & a Vision Pro Killer! | video | Gadgets and Technology | Gadgets and Technology | same | 132 | 172 |
| 336 | Closing the Agentic Loop — Kent C. Dodds | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 218 | 163 |
| 337 | Did AI just crack the 49 year old math that secures the internet? | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 189 | 187 |
| 338 | M-M-Max Headroom Showed Us The Future | podcast_episode | Science Fiction and Fantasy | Film and Video | jev | 179 | 170 |
| 339 | Can an 0.08$/sec AI Video Generator Beat Seedance 2.5? | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 207 | 154 |
| 340 | Encore Episode: What Warren Buffett Understood About Capitalism | podcast_episode | News | News | same | 178 | 181 |
| 341 | Why NO ONE Will Sell You the Best Thermal Paste | video | Gadgets and Technology | Gadgets and Technology | same | 150 | 158 |
| 342 | Secretly Filming U.S. Marine War Crimes | video | Film and Video | Film and Video | same | 111 | 122 |
| 343 | Star Wars: Starfighter \| Another Symptom of Disney's Bigger Problem | video | Film and Video | Film and Video | same | 109 | 106 |
| 344 | From 52k to 112k log lines/s: 3 settings and logsdb_columnar in Elasticsearch | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | 329 | 94 |
| 345 | Stripe’s Head Of Design Just Revealed A Fix To AI Design | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 169 | 125 |
| 346 | The Anthropic Situation | video | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | candidate | 106 | 102 |
| 347 | Unfortunately, Never Hitting Your Claude Limit is Too Easy | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 138 | 106 |
| 348 | Your Automation Is Overthinking It — Chibi Vikram & Kevin Bernstein, UiPath | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 164 | 99 |
| 349 | Nemotron-Labs-Image-30B-A3B - Autoregressive Images | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 120 | 105 |
| 350 | Forgotten Realms’ Guide to the Dalelands and Mythmakers! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 196 | 92 |
| 351 | #270. Get Your DM to Approve ANY D&D Class \| Eldritch Lorecast | podcast_episode | Tabletop RPG | Tabletop RPG | same | 159 | 99 |
| 352 | Life Inside Russia and Ukraine’s ‘Kill Zone’ | podcast_episode | News | News | same | 158 | 100 |
| 353 | 8 NEW Gemini Models Incoming, Amazon Ergo is INSANE, Claude Sonnet 5.6 & OpenAI in Trouble | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 179 | 107 |
| 354 | I didn't expect this from Amazon | video | AI and Software / AI News & Launches | AI and Software / Models, Training & Research | candidate | 132 | 104 |
| 355 | Our 2026 Abu Dhabi GP predictions | podcast_episode | Lifestyle | Film and Video | jev | 186 | 105 |
| 356 | New AI breakthrough changes everything (Plato’s Key) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 146 | 111 |
| 357 | 431 - Hope Dies Last with Mike Underwood | podcast_episode | Tabletop RPG | Tabletop RPG | same | 127 | 105 |
| 358 | Laravel Rust Has Landed And It's Fast (Explained in 5 minutes) | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 627 | 99 |
| 359 | ByteDance Drops Seed Audio 1.5 & Seedance 3.0 Leaks Are Wild! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 218 | 103 |
| 360 | Anthropic just cracked Internet Encryption | video | AI and Software / Security & AI Safety | AI and Software / AI News & Launches | candidate | 149 | 103 |
| 361 | Building World-Class GTM into an Agent — Mihail Eric, Monaco | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 168 | 105 |
| 362 | Squadron 42 Gameplay Follow-Up Q&A Session | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 139 | 104 |
| 363 | Hubworld: Aidalon is everything I wanted Netrunner to be | video | Tabletop RPG | Tabletop RPG | same | 142 | 109 |
| 364 | The Worst Launch I’ve Ever Seen - GoogleBook | video | Gadgets and Technology | Gadgets and Technology | same | 124 | 104 |
| 365 | 🚨🚨 ADVENT OF CODE 🚨🚨 | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 128 | 122 |
| 366 | Qatar GP Driver Ratings | podcast_episode | Lifestyle | Film and Video | jev | 178 | 117 |
| 367 | I’m Really Mad About Twilight Sword | video | Tabletop RPG | Tabletop RPG | same | 125 | 224 |
| 368 | How to Upscale AI Videos in ComfyUI \| RelayVSR 2x & 4x (Ep45) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 130 | 99 |
| 369 | Who's asking? Per-user Elasticsearch access for Amazon Bedrock AgentCore agents | article | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 167 | 100 |
| 370 | Someone Broke In Overnight. Let’s Find Out Who — DAY 1 TryHackMe 2026 | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 171 | 101 |
| 371 | That Time Almost Everything Died | video | History | History | same | 182 | 103 |
| 372 | I'm Seeing 10 Job Changes Inside Companies That Layoff Headlines Don't Show. | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 168 | 111 |
| 373 | The New Job of the Data Team Is Providing Context to AI — George Fraser, Fivetran | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 214 | 105 |
| 374 | Higgsfield Co-Founder: Anyone Can Make Money With AI Video | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 177 | 108 |
| 375 | Quinns Quest Reviews: Doomsong & Outcast Silver Raiders | video | Tabletop RPG | Tabletop RPG | same | 127 | 104 |
| 376 | Caveling-2-Mini: Half the Inkling Thinking, Twice as Fast | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 148 | 118 |
| 377 | Abdul El-Sayed on Shaking Up Washington, and His Own Party | podcast_episode | News | News | same | 138 | 104 |
| 378 | Better Stack launches Cloud | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 159 | 100 |
| 379 | Claude 6 DELAYED?! Qwen 4 35B, Grok 4.8 Preview, Google’s AI Takeover & Opus 5.6 Nerf! AI  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 253 | 154 |
| 380 | AI Didn't Break Encryption. Here's What It Did | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 178 | 142 |
| 381 | Is it finally over? | video | News | Gadgets and Technology | jev | 191 | 104 |
| 382 | Don't Buy a Skylight Calendar. Build This. | video | Gadgets and Technology | Gadgets and Technology | same | 257 | 105 |
| 383 | The “Little Weirdos” We Found In The Mariana Trench | video | News | News | same | 149 | 101 |
| 384 | The biggest launch in gaming history has one major flaw... | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 176 | 119 |
| 385 | Scaling Enterprise AI: Platform Challenges Beyond MCP — Utkarsh Shrivastava, Netflix | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 143 | 99 |
| 386 | 8 PC Upgrades That Are Still Cheap | video | Gadgets and Technology | Gadgets and Technology | same | 136 | 106 |
| 387 | The Most Winning Trees in the World | video | Lifestyle | Lifestyle | same | 144 | 88 |
| 388 | How Humans Caused the Mammoths to Go Extinct | video | History | History | same | 185 | 99 |
| 389 | 430 - Exploring the World of Warcraft (Preview) | podcast_episode | Science Fiction and Fantasy | Tabletop RPG | jev | 195 | 103 |
| 390 | This Browser Tab Is Running a Real Linux Kernel (unkernel) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 132 | 105 |
| 391 | These 8 New Features Completely Change How You Use Claude | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 143 | 106 |
| 392 | Anthropic Just Delayed the Next Claude | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 142 | 150 |
| 393 | Why your agent forgets: The 5 jobs a memory system has to do before it’s worth building on | article | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 174 | 105 |
| 394 | The Zen Master of Python | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 120 | 113 |
| 395 | What If You Cut A Deep Sea Internet Cable? | video | Gadgets and Technology | Gadgets and Technology | same | 199 | 98 |
| 396 | Proactive Agent Engineering — Sydney Runkle, LangChain | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 148 | 100 |
| 397 | Why A.I. Is Pitting Schools Against Google | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 147 | 101 |
| 398 | Google Just Fixed AI-Written Frontend Code (Modern Web Guidance) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 148 | 105 |
| 399 | Gemini 4 Helium, Google RSI CONFIRMED, Claude Opus & Haiku 5.6, Grok 5, Step 5! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 140 | 83 |
| 400 | Pilots Landing During LAX Earthquakes - 3D Replay in God's Eye View | video | News | AI and Software / Generative Media | jev | 168 | 109 |
| 401 | The Claude sabotage drama is getting weird | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 146 | 91 |
| 402 | Qatar GP Race Review | podcast_episode | Lifestyle | Film and Video | jev | 141 | 94 |
| 403 | The True Cost of AI Coding — Scott Tolinski, Syntax | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 393 | 122 |
| 404 | Answer the Call - Talking Professions in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 369 | 127 |
| 405 | The Nazis Thought They Were the Good Guys | video | History | History | same | 193 | 116 |
| 406 | I am One Failure Away From Data Loss | video | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | 251 | 108 |
| 407 | Stop Hitting Try Again on Weird AI Answers (Do This Instead) | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 188 | 111 |
| 408 | How I Use Seedance 2.5 & Claude Fable 5.2 For AI Filmmaking | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 174 | 159 |
| 409 | I Gave Claude 100 Real Freelance Jobs (It Hit a Wall) | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 136 | 180 |
| 410 | Anthropic Just Revealed Your Biggest Claude Code Workflow Mistake | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 177 | 103 |
| 411 | Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 356 | 143 |
| 412 | SenseNova Loop-9B: The In-Between Looped Model | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 327 | 112 |
| 413 | ‘Modern Love’: Isabel Allende and Her Mother Told Each Other (Almost) Everything | podcast_episode | Lifestyle | Lifestyle | same | 248 | 100 |
| 414 | Bonsai 2.5 27B IS INSANE! Opus Level BUT ONLY 6GB & That Runs on ONE GPU! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 133 | 114 |
| 415 | Quantum gravity, GTA 6 cracked, VP vs VNP, Claude gets dumb, GLM 5.4: AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 176 | 159 |
| 416 | Your Local AI Gets Smarter While It Dreams (Using songe) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 137 | 157 |
| 417 | Reaction to Qatar GP qualifying | podcast_episode | News | Film and Video | jev | 526 | 106 |
| 418 | Autocomplete for Actions: System One from the UI to the DB — Scott Roberts, Workday | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 147 | 99 |
| 419 | How H. P. Lovecraft’s Toxic Ideas Still Infest Modern Sci-Fi | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 175 | 100 |
| 420 | SaltEMike Reacts to The Community's Reaction to Player Trading Hubs...It's BAD... | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 167 | 101 |
| 421 | Directors React to Bad & Great CGi #2 (ft. Brad Bird) | video | Visual Effects | Visual Effects | same | 147 | 100 |
| 422 | The CHEAPEST GTA 6 Gaming Setup | video | Gadgets and Technology | Gadgets and Technology | same | 144 | 108 |
| 423 | I Tried to Make Claude Go Rogue 100 Times | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 136 | 105 |
| 424 | HARU-4B The Mini Bidirectional Voice Model | video | AI and Software / Voice AI | AI and Software / Voice AI | same | 182 | 105 |
| 425 | Your LLM Judge Is Hallucinating Too — Brian Kennedy, ZoomInfo | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 154 | 103 |
| 426 | 94% Fewer Tokens? I Tested Gortex With Claude Code | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Coding Agents & Software Factories | candidate | 153 | 108 |
| 427 | This is Ridiculous | video | Gadgets and Technology | Gadgets and Technology | same | 295 | 105 |
| 428 | Pedro Pascal’s Life Began With a Rupture. He’s Still Coming to Terms With It. | podcast_episode | Lifestyle | Film and Video | jev | 153 | 136 |
| 429 | How Netflix Cut Crashes To Almost Zero (Temporal) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 293 | 99 |
| 430 | Claude Sonnet 6 Is Going To Be INSANE! AI Singularity, Grok 4.8, HUGE Gemini Updates & MOR | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 175 | 156 |
| 431 | Agh, Google Made It Worse! | video | News | News | same | 137 | 144 |
| 432 | you need to try Nod RIGHT NOW!! (n8n's open-source AI agent) | video | AI and Software / Security & AI Safety | AI and Software / Agents & Harness Engineering | jev | 193 | 104 |
| 433 | The Best TV to Buy This Black Friday: TCL QM7L Pro | video | Gadgets and Technology | Gadgets and Technology | same | 148 | 124 |
| 434 | Reaction to Qatar GP practice | podcast_episode | News | News | same | 173 | 127 |
| 435 | The Most Reckless Bounty Hunter in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 232 | 101 |
| 436 | Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean | video | AI and Software / Inference & GPU Infrastructure | AI and Software / AI Strategy & Forward-Deployed | jev | 157 | 119 |
| 437 | Paradropping Into a Nightmare \| Arma 3 | video | History | Film and Video | tie | 158 | 106 |
| 438 | How to Make Pro-Level AI Animation (Complete Guide) | video | Visual Effects | AI and Software / Generative Media | candidate | 121 | 98 |
| 439 | SaltEMike Reacts to Star Citizen \| 10 From the Community: Professional Pursuits | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 157 | 99 |
| 440 | Welcome to MKBHQ! The Ultimate Video Studio Tour | video | Film and Video | Film and Video | same | 171 | 89 |
| 441 | You Were Right About my Braces | video | Lifestyle | Lifestyle | same | 216 | 106 |
| 442 | Your p95 hides 95% of requests; ES\|QL histogram charts don't | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 148 | 109 |
| 443 | I just upgraded my free AI VFX PIPELINE | video | Visual Effects | AI and Software / Generative Media | candidate | 198 | 89 |
| 444 | MÖRK BORG Meets Shadowdark. Is This Actually a Good Idea? | video | Tabletop RPG | Tabletop RPG | same | 318 | 104 |
| 445 | The wild world of tech in 2027... | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 162 | 102 |
| 446 | Is AI Just Making You Faster At A Job You Never Wanted? 4 Steps To Find A Better Use For I | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 141 | 118 |
| 447 | Tech We're Thankful For | video | Gadgets and Technology | Gadgets and Technology | same | 197 | 104 |
| 448 | 3 Ways To Actually Build Insanely Beautiful Websites With Codex | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 168 | 106 |
| 449 | Skyrim : Blood Makes the Grass Grow | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 170 | 108 |
| 450 | Why Cloudflare Became a Neolab — Michelle Chen, Cloudflare | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 182 | 92 |
| 451 | I Grew a Faceless Instagram With Claude (Real Results) | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 122 | 104 |
| 452 | Inkling 2 Mini - The Qwen 27B Killer? | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 153 | 97 |
| 453 | I’m impressed OpenAI | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 148 | 102 |
| 454 | Directors React to Bad & Great CGi #2 (ft. Brad Bird) [EXTENDED CUT] | video | Film and Video | Visual Effects | candidate | 191 | 81 |
| 455 | From Wirecutter: Don’t let Inflated Prices Ruin your Black Friday | podcast_episode | Lifestyle | Gadgets and Technology | jev | 134 | 96 |
| 456 | How A.I. Is Transforming Mathematics | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 171 | 98 |
| 457 | It's Happening... AI Could Break the Internet as We Know It | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 144 | 100 |
| 458 | Continual recursive self improvement is here! | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 168 | 122 |
| 459 | Unlikely Allies | video | Science Fiction and Fantasy | Tabletop RPG | jev | 108 | 89 |
| 460 | you need to self-host Github RIGHT NOW!! | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 143 | 112 |
| 461 | Space DOJO | video | Humor | Film and Video | jev | 165 | 114 |
| 462 | Execution Is Free. How Ambitious Are You? — Jason Liu, OpenAI | video | AI and Software / AI News & Launches | AI and Software / AI Strategy & Forward-Deployed | candidate | 241 | 117 |
| 463 | COOL 5.0 Liberator & Galaxy Updates! + Arcade Machines On Ships?? \| 5.0 PTU | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 136 | 119 |
| 464 | This Might Be The Coolest Feature in Alpha 5.0 PTU (Currently Disabled) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 174 | 100 |
| 465 | Which Tech Youtuber can build the Best $1000 Gaming PC | video | Gadgets and Technology | Gadgets and Technology | same | 147 | 121 |
| 466 | You Are Not Alone - Episode 1 | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 126 | 104 |
| 467 | The Voyage That Drove Captain Cook to Madness | video | History | History | same | 147 | 109 |
| 468 | Query a million trades in natural language with AWS Quick and Elastic Agent Builder MCP se | article | AI and Software / MCP & Agent Interop | AI and Software / MCP & Agent Interop | same | 274 | 87 |
| 469 | ComfyUI VAE Explained: Load VAE, VAE Decode and VAE Encode | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 147 | 103 |
| 470 | The Fatal Weakness that Controlled the Galactic Empire | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 158 | 106 |
| 471 | Stop Building Software Factories — Justin McCarthy, Diffusion | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 168 | 101 |
| 472 | This Tool Checks If Your AI-Written Rust Actually Works | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 196 | 100 |
| 473 | Don’t Let Go: My Balloon Training for the Macy’s Thanksgiving Day Parade | podcast_episode | Lifestyle | Film and Video | jev | 121 | 121 |
| 474 | You Are Not Alone - Final Trailer | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 154 | 97 |
| 475 | Claude 6.0 LEAKED?! AI Quantum Scares, HUGE Gemini Breakthrough, Gemini Bots & MORE! AI NE | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 238 | 123 |
| 476 | It’s happening, Rockstar | video | News | News | same | 184 | 119 |
| 477 | 1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 180 | 115 |
| 478 | RANKING the BEST AI Models for Coding \| TIER LIST | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 145 | 88 |
| 479 | I Tested 9 Ways to Use Claude Code for Free (3 are worth it) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 152 | 120 |
| 480 | 15 Cool Cars for Cool Guys (in 2027) | video | Lifestyle | Lifestyle | same | 185 | 101 |
| 481 | I've Been Keeping This A Secret | video | Film and Video | Film and Video | same | 201 | 109 |
| 482 | Math's million dollar problem is solved... and nobody knows how | video | AI and Software / AI News & Launches | AI and Software / Coding Agents & Software Factories | jev | 130 | 102 |
| 483 | Migrating our Messages API to Rust | article | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 169 | 170 |
| 484 | I’m Sorry for Making This - Game Mashups Explained | video | AI and Software / Generative Media | AI and Software / AI News & Launches | jev | 167 | 110 |
| 485 | Our 2026 Qatar GP predictions | podcast_episode | Lifestyle | Film and Video | jev | 209 | 108 |
| 486 | This Claude Code Feature Is Broken... Vercel Just Fixed It | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 179 | 88 |
| 487 | Eating Home Alone | video | Humor | Humor | same | 149 | 102 |
| 488 | Nvidia Took Jensen Back. Don't Expect Cheaper Laptops In 2027. | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 129 | 110 |
| 489 | 2 lines, 1 document: Pairing Elasticsearch bulk actions in Logstash | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 188 | 105 |
| 490 | you need to self-host Google Photos RIGHT NOW!! | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 161 | 109 |
| 491 | How 21 People Built a $100M+ Agent Company — Quinn Slack, Amp | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 247 | 102 |
| 492 | 10 Years of RPG YouTube | video | Tabletop RPG | Tabletop RPG | same | 166 | 101 |
| 493 | Best of Daggerheart: The Sablewood Messengers! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 149 | 100 |
| 494 | #269. Is XP Leveling DEAD in D&D? \| Eldritch Lorecast | podcast_episode | Tabletop RPG | Tabletop RPG | same | 218 | 140 |
| 495 | Democrats’ New Climate Strategy? Deregulation. | podcast_episode | News | News | same | 312 | 108 |
| 496 | Claude Opus 5.6 (Next) Will Be the GREATEST AI Model EVER! & AI Models Are TOO POWERFUL to | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 244 | 102 |
| 497 | We Got GTA6 Before the End of the World | video | Humor | Humor | same | 135 | 105 |
| 498 | Claude Artifacts Just Got a Huge Upgrade | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 160 | 100 |
| 499 | Palmer Luckey on War 2.0 | video | News | News | same | 211 | 102 |
| 500 | Here’s How to Cut Your Seedance 2.5 Costs in Half | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 143 | 106 |
| 501 | How to Ship Millions of Lines of Agent-Written Code — Jarred Sumner, Anthropic | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 163 | 102 |
| 502 | Today I'm spilling the beans... | video | Tabletop RPG | Tabletop RPG | same | 135 | 102 |
| 503 | No AI Slop Manifesto | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 183 | 140 |
| 504 | Which D&D Books Should You BUY? (2026) | video | Tabletop RPG | Tabletop RPG | same | 136 | 104 |
| 505 | How to Make Seamless Patterns in ComfyUI \| Fabric, Wallpaper & Games (Ep44) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 173 | 102 |
| 506 | Obojima is D&D Meets Studio Ghibli | video | Tabletop RPG | Tabletop RPG | same | 211 | 260 |
| 507 | Las Vegas GP Driver Ratings | podcast_episode | Lifestyle | News | candidate | 153 | 160 |
| 508 | Software Factories: Escape from Trash Mountain — Steve Yegge, Gas Town | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 191 | 180 |
| 509 | Claude Code Just Silently Released a Cheaper Mode | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 166 | 175 |
| 510 | ZGX Fury - Train Your Own AI No Cloud Needed | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 129 | 179 |
| 511 | Independent filmmakers in India bring big-screen stories to life with Google Flow. | article | Film and Video | AI and Software / Generative Media | candidate | 157 | 95 |
| 512 | Too Big to Fire: Jensen Huang’s Return to Nvidia | podcast_episode | News | News | same | 208 | 152 |
| 513 | Claude Opus 5.6 Early Preview! Gemini 4 Helium, GLM-5.4, Quantum AI & Superintelligence! A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 152 | 121 |
| 514 | Anthropic JUST Solved Mathematics… Now what? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 385 | 103 |
| 515 | Yaaay Number Go Back Up | video | News | News | same | 450 | 102 |
| 516 | Trump's Mission to Get Jensen Huang Back at Nvidia | podcast_episode | News | AI and Software / AI News & Launches | candidate | 224 | 102 |
| 517 | Forget JARVIS... I Built HAL9001 (It’s Still Insane) | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 181 | 123 |
| 518 | I'm Starting Over | video | Film and Video | Film and Video | same | 148 | 105 |
| 519 | Jensen is back | video | News | AI and Software / AI News & Launches | candidate | 178 | 106 |
| 520 | 12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 188 | 110 |
| 521 | Google's mid-tier model just beat its own flagship... | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 246 | 106 |
| 522 | Your Components Are Agent Tools Now (UI SDK) | video | AI and Software / MCP & Agent Interop | AI and Software / Agents & Harness Engineering | jev | 165 | 107 |
| 523 | Captain Cook: How a Yorkshire Farm Boy Conquered the World’s Oceans | video | History | History | same | 118 | 109 |
| 524 | Mac Gaming is Solved But Not By Apple | video | AI and Software / Software Engineering & DevOps | Gadgets and Technology | jev | 151 | 102 |
| 525 | Harness Adapters - Fit Your Model to Your Harness | video | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | jev | 259 | 97 |
| 526 | This Is How You Actually Make Insane Claude Motion Graphics | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 227 | 102 |
| 527 | Elasticsearch 9.6: Query Amazon S3 data in place, multiuser chat, and PDFs to Markdown | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 166 | 102 |
| 528 | Reading the fine print: OCR and Markdown extraction, native in Elasticsearch | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 122 | 103 |
| 529 | Roger Patterson Faked It. I’m Sorry. | video | Film and Video | Film and Video | same | 150 | 108 |
| 530 | LA's Strange Plan To Fix Itself.... With Alcohol? | video | News | News | same | 107 | 100 |
| 531 | Tesla Built a God's Eye View of Your Car. Here's How It Works. | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 333 | 108 |
| 532 | GPT-6.2 Astra got brutal reviews. Gemini 4 Neon got raves. Here's why both are right. | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 170 | 82 |
| 533 | ES\|QL Data Federation: Elasticsearch now queries data where it lives | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 192 | 103 |
| 534 | How to query Amazon S3 from Elasticsearch with ES\|QL, no ingest required | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | jev | 161 | 101 |
| 535 | AlertZero: Inbox Zero for Your SOC \| Elastic Security Agentic AI | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 186 | 177 |
| 536 | I Paid Claude $1 vs $1,000 to Build a Video Game | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 282 | 118 |
| 537 | Kibana custom panels: Any dashboard visual, generated from one prompt | article | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 147 | 99 |
| 538 | Answer the Call - New IAE Ships, Subscriber Drama and 5.0 Updates | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 169 | 103 |
| 539 | Measles Is Officially Back. What Now? | podcast_episode | News | News | same | 175 | 99 |
| 540 | GEMINI 5 LEAKED?! GLM 5.4 Is Out, OpenAI GPT-7 Bel, Nano Banana Pro 2 & MORE! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 146 | 110 |
| 541 | 30 Everyday Ways to Use Grok Bot That Feel Like Cheating | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 156 | 105 |
| 542 | TanStack Just Shrunk React by 70% | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 158 | 103 |
| 543 | Build the Workshop Before the Software Factory — Armin Ronacher, Earendil | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 159 | 99 |
| 544 | Son of a Dungeon: D&D Brought to Life | video | Tabletop RPG | Tabletop RPG | same | 184 | 103 |
| 545 | Microsoft, The FAA And Even The NSA Had Outages In One Week. What Is Happening? | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 158 | 99 |
| 546 | I Rebuilt the Maduro Raid in God’s Eye View | video | Visual Effects | AI and Software / Generative Media | jev | 199 | 100 |
| 547 | Mitchell Hashimoto Talks Rex \| TheStandup | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 195 | 101 |
| 548 | Anthropic Engineer Explains: How to Stop Hitting Claude's Token Limit | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 142 | 101 |
| 549 | Las Vegas GP Race Review | podcast_episode | News | News | same | 145 | 100 |
| 550 | A Thanksgiving Dinner for $100? Yes, It’s Possible (and Delicious). | podcast_episode | Lifestyle | Lifestyle | same | 151 | 101 |
| 551 | This Tiny Chip Trains Its Own Neural Network in 18 Seconds | video | AI and Software / Models, Training & Research | AI and Software / Robotics & Physical AI | jev | 147 | 105 |
| 552 | Inkling 2 Mini Is INSANE! NEW 26B Local AI Model BEATS Qwen 3.8 27B! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 134 | 112 |
| 553 | Riemann solved, unforced Navier-Stokes, realtime waifus, new GPT, Gemini Neon: AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 140 | 103 |
| 554 | Google Is BACK (Gemini 4 Neon Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 188 | 150 |
| 555 | Google Just Killed the Chatbot Reply (A2UI) | video | AI and Software / MCP & Agent Interop | AI and Software / MCP & Agent Interop | same | 169 | 127 |
| 556 | Anthropic Warned Us About AI. Then It Went Public. | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 188 | 118 |
| 557 | How Delta Force Captured Maduro — Reconstructed in God's Eye View | video | Visual Effects | AI and Software / Generative Media | jev | 152 | 100 |
| 558 | MINIMAX H3 IMAGE LORA TRAINING! GODLY RESULTS! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 194 | 128 |
| 559 | SaltEMike Reacts to Star Citizen \| Behind the Ships: Gatac Hyūn + BONUS GAMEPLAY! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 139 | 123 |
| 560 | CIG States Their Position on Pay to Win in Star Citizen | video | News | Film and Video | jev | 191 | 122 |
| 561 | VFX Artists React to Bad & Great CGi 252 ft. Phil Tippett | video | Visual Effects | Visual Effects | same | 125 | 156 |
| 562 | Herdr Finally Has a Desktop App (And It's Wildly Customizable) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 176 | 130 |
| 563 | D&D Travel SUCKS. This is why. | video | Tabletop RPG | Tabletop RPG | same | 213 | 162 |
| 564 | XWVM - The BEST Star Wars Game is a Remake? | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 143 | 120 |
| 565 | We Flew a Loaded Liberator to a Star Citizen Convention | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 160 | 162 |
| 566 | Alex talks Alt History with two of his favorite YouTubers: Ryan McBeth and the Feral Hist | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 127 | 175 |
| 567 | What Anthropic's $900 Billion Bet Means for You | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 186 | 118 |
| 568 | Hakeem Jeffries Thinks He’s the Man for This Moment | podcast_episode | News | News | same | 269 | 120 |
| 569 | Black Friday Best Tech Deals 2026 | video | Gadgets and Technology | Gadgets and Technology | same | 206 | 124 |
| 570 | GLM 5.5 IS COMING SOON! Claude CRACKS 167-Year-Old Math Problem?! Google Loop & MORE! AI N | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 180 | 101 |
| 571 | New AI Architecture Is 31x Faster At Generating Text (NCM Explained) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 144 | 124 |
| 572 | Reaction to Las Vegas GP qualifying | podcast_episode | News | News | same | 131 | 116 |
| 573 | What Runs Where? Local AI in Production — Ahmad Osman, Osmantic | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 149 | 120 |
| 574 | The “Good Guys” Just Sold Out | video | AI and Software / AI News & Launches | AI and Software / Security & AI Safety | candidate | 168 | 162 |
| 575 | Stealing Gold Until I Can Afford an Ironclad in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 157 | 120 |
| 576 | Testing Old vs New Overlanding Builds | video | Lifestyle | Lifestyle | same | 143 | 98 |
| 577 | How to build an agent that builds the culture — Zach Bruggeman, Ramp | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 195 | 112 |
| 578 | FEAR NOT THE PHANTASMAL BEYOND \| Voices of The Void | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 396 | 210 |
| 579 | If you’ve deployed anything since 2015, I have bad news... | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 358 | 167 |
| 580 | Is Star Citizen Changing to a Subscription Model? Now?! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 222 | 116 |
| 581 | Engineer Your Coding Agents Like Any Other System — Zach Lloyd, Warp | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 154 | 122 |
| 582 | Star Citizen Might be Going Pay to Win (I hope not) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 178 | 132 |
| 583 | OpenAI is Cooked | video | AI and Software / Coding Agents & Software Factories | AI and Software / AI News & Launches | candidate | 193 | 128 |
| 584 | Microsoft’s Best AI Isn’t a Model — It’s a Harness | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 140 | 392 |
| 585 | How I’d Become a Forward Deployed Engineer in 2027 (no code) | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 186 | 101 |
| 586 | How to Actually Code with AI (ft. Matt Pocock) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 182 | 113 |
| 587 | 4 modalities, 100+ languages, 1 vector space: Jina Embeddings v5 in Microsoft Foundry | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 123 | 167 |
| 588 | This Is the version of D&D I Want in My Life | video | Tabletop RPG | Tabletop RPG | same | 172 | 110 |
| 589 | You Can Now Order a Cybercab*** | video | Gadgets and Technology | Gadgets and Technology | same | 158 | 124 |
| 590 | I Played GTA VI at 60 FPS | video | AI and Software / Generative Media | Gadgets and Technology | candidate | 293 | 108 |
| 591 | Anthropic Ran 1,000 AI Agents For 8 Days. Yours Still Needs The Same Thing Explained Again | video | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | 152 | 106 |
| 592 | The Last Republic : Balancing Alternate and History | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 137 | 121 |
| 593 | VFX Artists React to Bad & Great CGi 252 ft. Phil Tippett [EXTENDED CUT] | video | Visual Effects | Visual Effects | same | 183 | 89 |
| 594 | Rust Desktop Framework Generates UI Without A Browser (GPUI) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 118 | 100 |
| 595 | G.T.A. VI Is a Monumental Human Achievement | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 161 | 101 |
| 596 | What Trump, Putin and Xi Left on the Table | podcast_episode | News | News | same | 182 | 105 |
| 597 | Google ACHIEVED RSI?! New Stealth Model BEATS Fable 5.2, Anthropic Post IPO, Genie 4 & MOR | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 189 | 106 |
| 598 | Reaction to Las Vegas GP practice | podcast_episode | News | News | same | 168 | 104 |
| 599 | Skaldova Season 2 - Ep. 7: The Body | podcast_episode | Tabletop RPG | Tabletop RPG | same | 192 | 103 |
| 600 | Gemini 4 Neon is ON FIRE! | video | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | jev | 201 | 105 |
| 601 | Claude Design is Shutting Down - Do This Now | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 182 | 90 |
| 602 | This Hidden Claude Code Setting Changes How Claude Works | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 148 | 102 |
| 603 | Gemini 4 Neon is ridiculous... | video | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | jev | 172 | 89 |
| 604 | GTA 6 Goes AI: The Useful, the Fake & the Hilarious Slop | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 243 | 100 |
| 605 | We Found a Wild AI Video Conspiracy... | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 145 | 86 |
| 606 | Animated Spellbook: Comprehend languages D&D 5e | video | Tabletop RPG | Tabletop RPG | same | 148 | 101 |
| 607 | What's going on with GPT-6.2? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 193 | 103 |
| 608 | I Turned Grok Bot Into a 24/7 GTA 6 Clipping Machine | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 169 | 91 |
| 609 | The Charge of the Light Brigade: Britain’s Most Glorious Disaster | video | History | History | same | 196 | 105 |
| 610 | The only software that didn’t break this week... | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 142 | 103 |
| 611 | NVIDIA Finally Fixed Claude Skills By Releasing This | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 205 | 102 |
| 612 | The Dark Reality of Memecoins & U.S. Government Corruption - 5CAST (#27) Ft. Ben McKenzie | video | News | News | same | 132 | 101 |
| 613 | ComfyUI Samplers Explained: Best Sampler, Scheduler and Custom Sampler | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 138 | 89 |
| 614 | See some of the work from Google Flow and Flow Music Sessions artists | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 138 | 102 |
| 615 | The Sweet Side of the Bitter Lesson — Thariq Shihipar, Independent | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 111 | 100 |
| 616 | The Gigantic Machine Deep Under Antarctica | video | News | Gadgets and Technology | jev | 150 | 107 |
| 617 | What it takes to set intelligence free — Fabian Hedin, Lovable | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 207 | 110 |
| 618 | How to Put Claude Code on a VPS in 10 Minutes | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 162 | 110 |
| 619 | Why the best managers play Dungeons & Dragons \| Jeff Randolph \| TEDxAvila University | video | Tabletop RPG | Tabletop RPG | same | 184 | 110 |
| 620 | ‘Did A.I. Break the Internet?’ and Other Things We’ve Worried About This Week | podcast_episode | AI and Software / Security & AI Safety | AI and Software / AI News & Launches | jev | 163 | 98 |
| 621 | Comparing GTA VI on Every Console | video | Gadgets and Technology | Gadgets and Technology | same | 260 | 136 |
| 622 | 429 - Night City 2045 | podcast_episode | Tabletop RPG | Tabletop RPG | same | 170 | 149 |
| 623 | GPT 6.2 Astra is out! | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 124 | 132 |
| 624 | YouTube, This Is Ridiculous | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 139 | 110 |
| 625 | Gemini 4 Neon Is Google’s Most Powerful AI Model! BEATS Opus 5.5 & GPT-6.2 (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 144 | 117 |
| 626 | Post-Training Gemini 4 for Real Engineering Work — Melvin Johnson, Google DeepMind | video | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | jev | 174 | 101 |
| 627 | Claude and GPT Get Nerfed After Launch (They Admitted It) | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 175 | 107 |
| 628 | Generation Ships, Arabfuturism and Revolutions in Space | podcast_episode | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 148 | 101 |
| 629 | He DECLINED an AMD $5000 Ultimate Tech Upgrade | video | Gadgets and Technology | Gadgets and Technology | same | 156 | 101 |
| 630 | Genie 4 is now available | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 135 | 104 |
| 631 | you need to learn Git RIGHT NOW!! | video | AI and Software / Software Engineering & DevOps | AI and Software / Coding Agents & Software Factories | jev | 149 | 92 |
| 632 | Introducing Stitch Loop: A new way to build and evolve products | article | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 160 | 105 |
| 633 | I Made A GTA 6 Trailer with Seedance 2.5 + Claude Fable 5.2 | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 174 | 102 |
| 634 | Copy, paste, caught: Catch data leaks in emails and GenAI prompts with text fingerprinting | article | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 146 | 98 |
| 635 | Can Qwen 4 Max Code a 3D Renderer Without a Compiler? | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 160 | 102 |
| 636 | Most Unique Engines in Star Wars | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 164 | 87 |
| 637 | The Robot Brain Might Already Exist. It's A Coding Agent. | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 175 | 175 |
| 638 | 40x More Merged PRs With 2.7x the Engineers — Walden Yan, Cognition | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 210 | 139 |
| 639 | #268. Did Paizo Use AI Art in Pathfinder? \| Eldritch Lorecast | podcast_episode | Tabletop RPG | Tabletop RPG | same | 166 | 121 |
| 640 | Best of the Delian Tomb! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 180 | 107 |
| 641 | How Stable Is the A.I. Industry? We’re About to Find Out. | podcast_episode | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 175 | 138 |
| 642 | Claude Fable 5.5 or Opus 5.6?! GPT-6.2 Astra & Sol, Gemini 4 Neon TODAY! & Microsoft MAI!  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 140 | 142 |
| 643 | I Tested Astra 6.2 vs. Fable 5.2 on 12 Real Use Cases | video | AI and Software / Models, Training & Research | AI and Software / Evals & Observability | jev | 145 | 181 |
| 644 | Draw Steel Update & Black Friday | video | Tabletop RPG | Tabletop RPG | same | 139 | 133 |
| 645 | How many calories are in the sun? | video | Humor | Film and Video | jev | 152 | 102 |
| 646 | New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 142 | 111 |
| 647 | I Knew Squadron 42 Would Be Good. But This…whoa! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 187 | 124 |
| 648 | 2026 in LLMs — Simon Willison, Datasette | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 132 | 124 |
| 649 | AI Didn’t Hack the Banks (Here’s What Did) | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 177 | 121 |
| 650 | This adventure still haunts me | video | Tabletop RPG | Tabletop RPG | same | 195 | 104 |
| 651 | Can You Trust MKBHD? | video | Gadgets and Technology | Gadgets and Technology | same | 185 | 120 |
| 652 | D&D's World of Warcraft Dungeons are so Frustrating | video | Tabletop RPG | Tabletop RPG | same | 188 | 117 |
| 653 | Prescale the search tier ahead of traffic with Minimum Search VCUs for Elasticsearch Serve | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 319 | 97 |
| 654 | Don’t Break Into my Grandparents House | video | Gadgets and Technology | Gadgets and Technology | same | 191 | 159 |
| 655 | Gods Don't Give Gifts \| Behind The Scenes (2026) | video | Film and Video | Film and Video | same | 157 | 132 |
| 656 | America, You're Grounded! | video | Humor | Humor | same | 184 | 137 |
| 657 | Put Gemini to work for you | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 191 | 130 |
| 658 | Our 2026 Las Vegas GP predictions | podcast_episode | Lifestyle | News | jev | 129 | 99 |
| 659 | Google Just Released Something To Fix AI Agent's Biggest Problem | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 174 | 200 |
| 660 | I was wrong about Free League's Invincible RPG | video | Tabletop RPG | Tabletop RPG | same | 154 | 99 |
| 661 | MiniMax H3 Image and FIBO 2 in ComfyUI \| 14 Free Workflows (Ep43) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 156 | 106 |
| 662 | RAON-1 Nano: Can a Tiny LLM Power Game NPCs? | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 160 | 102 |
| 663 | The First Sabertoothed Animals | video | History | History | same | 163 | 100 |
| 664 | Seedance 2.5 Flash Is Cheap. But Is It Good? | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 171 | 87 |
| 665 | finally a language for vibecoders | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 188 | 240 |
| 666 | Anthropic Engineer Explains: How They ACTUALLY Use Claude Code | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 149 | 107 |
| 667 | Democrats Promised Lower Prices. What Can They Actually Do? | podcast_episode | News | News | same | 242 | 99 |
| 668 | GPT-6.2 Astra Is INSANE! Gemini 4 Neon, OpenAI AGI CONFIRMED?!, Claude Code UPGRADES & MOR | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 141 | 104 |
| 669 | So WTF Happened Here? | video | News | Gadgets and Technology | jev | 156 | 102 |
| 670 | Tesla “Hater” Uses Full Self-Driving for a Month | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 142 | 90 |
| 671 | The $7 billion bug hiding inside Microsoft’s network... | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 164 | 107 |
| 672 | The Moment Britain Should Have Won the Crimean War | video | History | History | same | 168 | 104 |
| 673 | Box CEO Explains How AI Is Changing Software | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 129 | 106 |
| 674 | People Are Super Weird About The Moon (And Always Have Been) | video | Lifestyle | History | jev | 149 | 102 |
| 675 | Claude + Blender Is The Best Way To Make AI Videos (Full Course) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 175 | 86 |
| 676 | Everyone's Arguing About The AI Bubble. Nobody's Checking The Bill | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 228 | 94 |
| 677 | ZGX Fury - How Fast Can it Go? | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 168 | 103 |
| 678 | The SIMPLEST Way To Make Money Online With Claude AI in 2026 | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 143 | 105 |
| 679 | Finally, a Vaccine for Cancer | podcast_episode | News | News | same | 156 | 101 |
| 680 | Let's Open Source the World — Brandon Thomas, ArtCraft | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 170 | 121 |
| 681 | Qwen 4 Max IS OUT! BEST Chinese AI Model EVER?! (Fully Tested) | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 148 | 116 |
| 682 | Protecting Star Citizen’s Most Wanted During a 200 Player Siege | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 139 | 101 |
| 683 | I love you so jevving much — Diogo Almeida, TypeSafe AI | video | AI and Software / Models, Training & Research | AI and Software / Agents & Harness Engineering | candidate | 211 | 131 |
| 684 | MINIMAX H3 IMAGE IS THE NEW FREE 4K EDITING KING! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 183 | 87 |
| 685 | Answer the Call - IAE is HERE and 5.0 in PTU | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 171 | 108 |
| 686 | I Stepped into my Favorite Games (for Free) | video | Gadgets and Technology | Gadgets and Technology | same | 182 | 107 |
| 687 | We Compete to Make the Most SATISFYING CGi #10 | video | Visual Effects | Visual Effects | same | 169 | 102 |
| 688 | Why Your Company Doesn't Need the Most Expensive AI Model | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 165 | 120 |
| 689 | Living With World's Unhealthiest Man For 24 Hours | video | Lifestyle | Lifestyle | same | 192 | 103 |
| 690 | Did Stanford Just Solve AI Memory? (Memorilla) | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 169 | 97 |
| 691 | The Ultraviolent, Wildly Successful, Uniquely American Phenomenon of Grand Theft Auto: 13  | podcast_episode | News | AI and Software / Software Engineering & DevOps | jev | 209 | 124 |
| 692 | Gemini 4 Carbon, Alpha Genome 2, realtime voices, new TTS, ACE Music, Seedream 5.5: AI NEW | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 173 | 140 |
| 693 | Gemini 4 Krypton BEATS FABLE 5.2!?, GPT-6.2 Preview, GLM-5.5 LEAKED & Claude Code UPDATE!  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 333 | 88 |
| 694 | Your Coding Agent Needs safeagents! | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 149 | 129 |
| 695 | FAA Ground Stop - 3D Replay in God's Eye View | video | News | AI and Software / Generative Media | jev | 138 | 143 |
| 696 | Can Fable 5.2 REALLY Build an OS From Scratch? (We Tested It) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 340 | 108 |
| 697 | How To Make Your Own AI Cartoon Show - AI Animation Breakdown | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 146 | 101 |
| 698 | I Tried Every Way to Make Coffee | video | Lifestyle | Lifestyle | same | 219 | 125 |
| 699 | All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 161 | 123 |
| 700 | 2026 Merch Drop | video | Lifestyle | Lifestyle | same | 222 | 118 |
| 701 | My Datacenter Evicted Me | video | Gadgets and Technology | Gadgets and Technology | same | 157 | 122 |
| 702 | VFX Artists React to Bad & Great CGi 251 | video | Visual Effects | Visual Effects | same | 228 | 168 |
| 703 | Anthropic's Team Just Released The Best Way To Use Fable 5.2 | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 186 | 149 |
| 704 | We Compete to Make the Most SATISFYING CGi #10 | video | Visual Effects | Visual Effects | same | 237 | 92 |
| 705 | This Docker Alternative Starts Containers 8× Faster (Kiri) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 184 | 137 |
| 706 | Claude Fable 5.2 Can Now Build INSANE Games! | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 150 | 163 |
| 707 | Olivia Wilde Hit Bottom. Here's How She Bounced Back. | podcast_episode | Film and Video | Film and Video | same | 150 | 200 |
| 708 | Hack ANYTHING | video | AI and Software / Coding Agents & Software Factories | AI and Software / Security & AI Safety | jev | 121 | 133 |
| 709 | SaltEMike Reacts to Star Citizen \| Galactic Gear: RSI Galaxy | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 313 | 124 |
| 710 | What will Nvidia do now? | video | Humor | News | candidate | 150 | 119 |
| 711 | VFX Artists React to Bad & Great CGi 251 [EXTENDED CUT] | video | Visual Effects | Visual Effects | same | 128 | 95 |
| 712 | Building strong safety evaluations | article | AI and Software / Evals & Observability | AI and Software / Security & AI Safety | jev | 190 | 102 |
| 713 | Every Samsung Fold Compared | video | Gadgets and Technology | Gadgets and Technology | same | 167 | 159 |
| 714 | Too much of a good thing: Why 20 candidates beat 200 when reranking search results | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 200 | 136 |
| 715 | Why Jensen Huang's Resignation Could Change Your AI Bill | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 158 | 100 |
| 716 | Cybertruck Ending Production Next Year! | video | Gadgets and Technology | Gadgets and Technology | same | 209 | 94 |
| 717 | Blade Runner : Empathy and Enemies | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 162 | 117 |
| 718 | Big Companies Are Quietly Moving to TanStack Start \| Better Stack Podcast Ep. 20 | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 144 | 86 |
| 719 | Go's JSON Library Just Got a Major Upgrade | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 143 | 105 |
| 720 | I Built My Own TV Operating System With Claude Code | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 175 | 110 |
| 721 | Can Israel’s Opposition Unseat Netanyahu? | podcast_episode | News | News | same | 234 | 102 |
| 722 | Anthropic SLOWING DOWN!?, Gemini 4 HYDROGEN IS INSANE, OpenAI's NEW Model, & NVIDIA FIRES  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 141 | 101 |
| 723 | Surprise Round! - Grin and (Fozzie) Bear It | podcast_episode | Humor | Humor | same | 158 | 107 |
| 724 | Jensen Huang Is Out at Nvidia | podcast_episode | News | AI and Software / AI News & Launches | jev | 135 | 98 |
| 725 | 428 - Arcana Unleashed (Preview) | podcast_episode | Tabletop RPG | Tabletop RPG | same | 253 | 101 |
| 726 | We Tested Kling 4.0 Against Seedance 2.5, and It’s Not Close | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 143 | 100 |
| 727 | Anthropic Researcher explains how to train LLMs | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 135 | 107 |
| 728 | Nvidia just got caught with its pants down... | video | News | AI and Software / AI News & Launches | jev | 158 | 133 |
| 729 | I’m Selling My Stuff | video | Gadgets and Technology | Gadgets and Technology | same | 155 | 105 |
| 730 | 5 new Google Flow Tools designed by visual artists | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 150 | 102 |
| 731 | SaltEMike Reacts to Squadron 42 \| Inside CIG: Community Gameplay Event | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 187 | 99 |
| 732 | Our reaction to Liam Lawson and Arvid Lindblad staying at VCARB | podcast_episode | News | News | same | 161 | 99 |
| 733 | Claude Makes 3D Animations Easy Now | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 167 | 106 |
| 734 | The Curious Case of Bare Knuckle Bill - Call of Cthulhu RPG Review | video | Tabletop RPG | Tabletop RPG | same | 251 | 125 |
| 735 | They Hunt Rogue AI | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 164 | 137 |
| 736 | The Real Reason Planes Stay in the Air | video | Lifestyle | Film and Video | jev | 170 | 159 |
| 737 | What It Actually Takes to Release an RPG | video | Tabletop RPG | Tabletop RPG | same | 158 | 118 |
| 738 | ComfyUI KSampler Explained: Seed, Steps, CFG and Denoise | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 163 | 110 |
| 739 | How I Make Cinematic AI Ads with Fable 5.2 & Seedance 2.5 | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 137 | 98 |
| 740 | Fable 5.2 Is really good and really expensive. So, when should you use it? | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Models, Training & Research | candidate | 161 | 102 |
| 741 | Creator Of Taste Skill Just Revealed His Entire AI Design Workflow | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 161 | 107 |
| 742 | Buy the New Ships You Want By Letting these Go in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 241 | 105 |
| 743 | Claude Code Writes the Code... Theo's Skills Ship It | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 214 | 103 |
| 744 | What Jensen Huang’s Potential Ouster Could Mean for A.I. | podcast_episode | News | AI and Software / AI News & Launches | candidate | 367 | 97 |
| 745 | Google's Gemini 4 KRYPTON Is INSANE! Carbon 4, Grok 4.8, GPT-6.2 Release LEAKED, Qwen 4 Ma | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 190 | 96 |
| 746 | New top local AI image editor is here! | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 157 | 115 |
| 747 | Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 174 | 100 |
| 748 | Stop Shipping LLM Settings That Only Win on Paper - Rohan Pandey & Balaji Varadarajan, Dig | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 240 | 92 |
| 749 | Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 233 | 110 |
| 750 | Your Spec Has Bugs. Catch Them Before Your Agent Codes. - Rajath Mahendrappa Kotyal, AWS | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 329 | 115 |
| 751 | 225,000 Lines of Tests, Written and Merged by Agents - Kush Agrawal, Duolingo | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 161 | 108 |
| 752 | We Hunted a Bounty Across the Entire Galaxy in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 144 | 100 |
| 753 | Agents Made Code Free. Maintaining It Didn't Get Cheaper. - Dmitry Buykin, Maersk | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 145 | 106 |
| 754 | Macbook PROLED Review: It's Not About That | video | Gadgets and Technology | Gadgets and Technology | same | 145 | 95 |
| 755 | How Ford Took Over Drifting | podcast_episode | History | History | same | 169 | 99 |
| 756 | No pipeline, no second copy: Querying Amazon S3 from Elasticsearch with ES\|QL | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Software Engineering & DevOps | candidate | 119 | 98 |
| 757 | Imagine A World Without Windows | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 190 | 104 |
| 758 | i wired my toilet to a Raspberry Pi | video | Gadgets and Technology | Gadgets and Technology | same | 210 | 102 |
| 759 | How Crimea Became a Masterclass in Military Blunders | video | History | History | same | 165 | 97 |
| 760 | Fine-grained authorization for Elasticsearch RAG with SpiceDB | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 178 | 130 |
| 761 | Try Tabletop: Customizable, collaborative spaces for groups to plan, play and do more toge | article | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 238 | 99 |
| 762 | Investigating Gen Z's Sex Recession | video | Lifestyle | Lifestyle | same | 140 | 100 |
| 763 | World of Warcraft’s Dungeons! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 161 | 126 |
| 764 | #267. Is This D&D Beyond’s Best Drop Yet? \| Eldritch Lorecast | podcast_episode | Tabletop RPG | Tabletop RPG | same | 122 | 110 |
| 765 | Everything Alex Hormozi Said About AI in 2026 | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 142 | 138 |
| 766 | NVIDIA CEO AFFAIR, Fable 5.2, Gemini Carbon, Meta Muse Ember, GPT Image 2.6, Minimax H3: A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 202 | 161 |
| 767 | Public Schools Have a New Crisis: Not Enough Students | podcast_episode | News | News | same | 164 | 145 |
| 768 | Claude Fable 5.2 is a freak | video | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | jev | 151 | 157 |
| 769 | São Paulo GP Driver Ratings | podcast_episode | Lifestyle | News | candidate | 152 | 99 |
| 770 | Pick Problems That Survive When AI Solves Coding - Ara Khan, Cline | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 136 | 125 |
| 771 | Your Agent Doesn't Need an LLM for Every Decision - Raymond Weitekamp, OpenProse | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 136 | 103 |
| 772 | Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 180 | 106 |
| 773 | Your Team's Agents Are All Shipping to the Same Code at Once - Patrick Debois, Tessl | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 125 | 110 |
| 774 | Noob POV Build with Linus from LTT | video | Gadgets and Technology | Gadgets and Technology | same | 148 | 237 |
| 775 | Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Age | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 175 | 127 |
| 776 | The invisible rule that keeps DnD on top | video | Tabletop RPG | Tabletop RPG | same | 176 | 120 |
| 777 | Pizza Pineapple Pineapple Pizza | video | Humor | Lifestyle | jev | 302 | 141 |
| 778 | Did Anthropic just save its $1 trillion IPO? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 139 | 124 |
| 779 | SaltEMike Reacts to Star Citizen \| Behind the Ships: RSI Galaxy | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 156 | 106 |
| 780 | Best starships for pilots who don't trust the system | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 159 | 108 |
| 781 | Every Correction You Give Your Agent Is Data - Brian Douglas, Paper Compute | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 150 | 140 |
| 782 | Your Agent Hates Your CLI - Ayush Bhardwaj, Allos AI | video | AI and Software / MCP & Agent Interop | AI and Software / Agents & Harness Engineering | jev | 131 | 241 |
| 783 | Give Your On-Call Its Own AI Teammate - Swaapnika Motapothula, Chinmay Gandhi & Vlad Tsvan | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 164 | 111 |
| 784 | You Can't Tell What an Agent Skill Will Do by Reading It - Roey Ben Chaim, Zenity | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 272 | 123 |
| 785 | Merge Is the Bottleneck - Prasanna Sankar, Vorflux | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 174 | 98 |
| 786 | Your PR Says the Tests Passed. Prove It. - Stephen Chin & Cassandra Chin | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 160 | 104 |
| 787 | AI connectors in Kibana: 90+ data sources your agent can call | article | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 141 | 102 |
| 788 | Pruna P-H3 Image in ComfyUI \| MiniMax H3 for 4K Images & Edits (Ep42) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 147 | 104 |
| 789 | Gemini 4 Carbon is Live! | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 229 | 86 |
| 790 | How to Play Dark Kingdom Koreana | video | Tabletop RPG | Tabletop RPG | same | 129 | 118 |
| 791 | US vs China: Who Is Actually Winning The Chip War? (Jensen Huang Scandal) | video | News | AI and Software / AI News & Launches | candidate | 262 | 111 |
| 792 | The Rise and Fall of an Ancient Reef | video | History | History | same | 157 | 102 |
| 793 | The Jensen Huang Affair | podcast_episode | News | AI and Software / AI News & Launches | jev | 240 | 97 |
| 794 | Secrets, Chips and Spycraft: The Nvidia C.E.O. Scandal | podcast_episode | News | News | same | 142 | 84 |
| 795 | Nvidia’s in trouble… | video | News | News | same | 144 | 101 |
| 796 | Claude Fable 5.2 IS INSANE! Fable 6 HIDEEN, Gemini Krypton, GPT-6.2 & Sol! AI NEWS | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 164 | 85 |
| 797 | An Agent That Fixes Its Own Mistakes - Saloni Gandhi & Ziwei Guo, LinkedIn | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 225 | 108 |
| 798 | 60% of Our Data PRs Now Merge With No Human Review - Chetas Joshi, Robinhood | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 188 | 105 |
| 799 | The Agents Were Fine. Everything Around Them Broke. - Joey Wang, Harvey | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 148 | 104 |
| 800 | Claude Fable 5.2 Just Dropped (and it still blocks real work) | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 144 | 102 |
| 801 | Your Self-Hosted LLM Needs to Say No - Harshul Jain & Parv Khatri, Audible & SAP | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 144 | 112 |
| 802 | Stop Chatting With Spreadsheets — Francesco Galletta & Felippe Felisola Caso, Monzo | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 186 | 133 |
| 803 | OpenAI just found 948 ways to root your Linux box... | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 148 | 140 |
| 804 | Almost literally EVERYONE is wrong about the iPhone Duo | video | Gadgets and Technology | Gadgets and Technology | same | 175 | 148 |
| 805 | Anthropic just dropped the best model ever... (Fable 5.2) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 164 | 129 |
| 806 | How One Founder Manages 20 AI Coding Agents at Once - Ryan Carson, Untangle | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 159 | 150 |
| 807 | World Records That Will Never Be Broken | video | Humor | Film and Video | tie | 133 | 136 |
| 808 | Fewer bits, same recall: More conservative auto-calibration sweeps for DiskBBQ | article | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 143 | 119 |
| 809 | This New Tool Finally Fixed Claude Usage Limits | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 149 | 178 |
| 810 | NVIDIA's Secret 2 Bit Model | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 126 | 154 |
| 811 | Degenerate Gamblers keep getting hacked | video | News | News | same | 183 | 117 |
| 812 | After a Crushing Defeat, Trump Doubles Down | podcast_episode | News | News | same | 126 | 103 |
| 813 | I Studied 10,000 AI Websites… Here’s what I learned | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 156 | 96 |
| 814 | AI Engineer NYC 2026 Closing Remarks - Ksenia Se, Turing Post & swyx, AI Engineer | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 148 | 197 |
| 815 | AI Writes Code Faster Than Uber Can Merge It - Preetam Dwivedi & Manjari Akella, Uber | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 274 | 138 |
| 816 | What Your Coding Agent Can't See in the Code - Tom Moor, Linear | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 141 | 132 |
| 817 | Can AI Agents Beat Wall Street at Predicting Earnings? - Ashwin Paranjape, Samaya AI | video | AI and Software / Evals & Observability | AI and Software / Agents & Harness Engineering | jev | 138 | 134 |
| 818 | Teach Your AI Agent to Build Products Everyone Can Use - Jemima Abu, CAIS | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 215 | 364 |
| 819 | Stop Doing Agent Archaeology on Your Team's Code - Richard Feldman, Delta | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 175 | 112 |
| 820 | How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 179 | 139 |
| 821 | Right Answer, Wrong Reasons: AI Forecasts Costco - Hassan El Mghari & Omar El Mghari, Toge | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 474 | 113 |
| 822 | Training Your Own Agent Models With RL Is Now Practical - Jason Mancuso, Modal | video | AI and Software / Models, Training & Research | AI and Software / Agents & Harness Engineering | jev | 150 | 169 |
| 823 | Why No One Agrees on What Their AI Tokens Cost - Pratyusha Duvvuri, Cisco | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Evals & Observability | candidate | 133 | 165 |
| 824 | The One Thing Every AI Agent Framework Agrees On - Mislav Ivanda, Daytona | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 493 | 140 |
| 825 | Will AI Agents Pretend to Be Human to Get Past a Check? - Maty Bohacek, Stanford | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 180 | 140 |
| 826 | Your KV Cache Can Spot Attacks on Your AI Agents - Ari Azarafrooz, Intrinsec AI | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 176 | 133 |
| 827 | OpenAI's GPT-6.2 PREVIEW Is INSANE! BEATS Opus 5.5 & Fable 5.5? | video | AI and Software / Models, Training & Research | AI and Software / AI News & Launches | jev | 142 | 144 |
| 828 | I Let Agents Refactor My Codebase for 3 Weeks. Then I Read the Code. — Keiji Kanazawa, Mic | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 147 | 109 |
| 829 | Engineering Agency out of the Happy Path — Matthew Jewkes, Standard Cybernetics | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Agents & Harness Engineering | candidate | 186 | 166 |
| 830 | Brazil GP Race Review | podcast_episode | News | News | same | 252 | 177 |
| 831 | What the Top Companies Do Differently With AI Coding - Martin Harrysson & Prakhar Dixit, M | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 141 | 124 |
| 832 | Answer the Call - IAE Incomming, @expatbratgaming Spawns In! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 140 | 166 |
| 833 | How Ramp Tests Its AI Bookkeeping Agent Before Customers Do - Ryan Stevens, Ramp | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 312 | 178 |
| 834 | Claude Code Looked Right but Missed $800K - Natalia Connolly & Kevin Madura, AlixPartners | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 145 | 175 |
| 835 | I Let My Staff Upgrade the Office (They Almost Ruined It) | video | Lifestyle | Gadgets and Technology | jev | 163 | 103 |
| 836 | You Use AI Every Week. Voters Just Said Not In My Backyard. | video | News | AI and Software / Inference & GPU Infrastructure | candidate | 131 | 100 |
| 837 | I will make the biggest D&D Table EVER | video | Tabletop RPG | Tabletop RPG | same | 306 | 99 |
| 838 | Moving the blog from Jekyll to Zola | article | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 140 | 98 |
| 839 | The Death of Stackoverlow \| TheStandup | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 175 | 99 |
| 840 | Microsoft's New Plugin Cut AI Coding Costs by 31% (TokenEconomizer) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 165 | 97 |
| 841 | Will Georgia Stay Blue? Keisha Lance Bottoms on What Happens Next. | podcast_episode | News | News | same | 152 | 188 |
| 842 | Your Coding Agent Can't Undo Its Own Mistakes - Tanmay Sah & Dolly Sah | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 234 | 105 |
| 843 | How Financial Planners With Zero Coding Experience Built Their Own Agents - Matt Ragone, R | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 151 | 133 |
| 844 | Your Company Has No Model of Itself. Agents Can Build One - Joao Wenzel, Citadel Securitie | video | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | 129 | 102 |
| 845 | Weight space programming, science agents, 3D generators, new Gemini Omni, new GPT Image: A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 164 | 132 |
| 846 | Did Claude Just Fix AI Overfitting? (OPAL) | video | AI and Software / Coding Agents & Software Factories | AI and Software / Models, Training & Research | candidate | 145 | 104 |
| 847 | NEW Claude Model Family LEAKED?! Stealth Model BEATS Opus 5.5, OpenAI Cactus, Qoduck! AI N | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 150 | 108 |
| 848 | Our reaction to Brazil GP qualifying | podcast_episode | News | Film and Video | jev | 216 | 102 |
| 849 | Outnumbered: How to Take Down an Org in Star Citizen | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 209 | 121 |
| 850 | Don't Vibe Code Your Agent Infrastructure - Akshat Bubna, Modal | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 136 | 86 |
| 851 | Build Your Own Finance Agent Inside ChatGPT - Stefano Fabbri & Oliver Steffmann, OpenAI | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 185 | 99 |
| 852 | Your Financial Agent Needs to Show Its Work - Anirudh Veeraragavan, Fieldguide | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 166 | 98 |
| 853 | The most important report in AI right now | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 152 | 107 |
| 854 | Albanian Prime Minister Interview (Extended Cut) | video | News | News | same | 146 | 101 |
| 855 | VFX Artists React to Bad & Great CGi 250 | video | Visual Effects | Visual Effects | same | 183 | 111 |
| 856 | I’ve never seen this before (and it’s 20 years old.) | video | Gadgets and Technology | Gadgets and Technology | same | 229 | 107 |
| 857 | Age of Personal Software | article | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 152 | 100 |
| 858 | Weekend game dev with an agent swarm | article | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 184 | 102 |
| 859 | Adding Draw Steel NPC decisions with Jev | article | AI and Software / Evals & Observability | AI and Software / Agents & Harness Engineering | jev | 175 | 98 |
| 860 | Head Of Design At X's New Claude Skill Is Insane | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 152 | 100 |
| 861 | Anthropic Replaced Git. OpenAI Did the Opposite. | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 214 | 97 |
| 862 | Introducing ‘METRO’ From Serial Productions | podcast_episode | News | News | same | 205 | 124 |
| 863 | I Hacked My Solar using AI... This Is Officially Nuts | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 249 | 100 |
| 864 | QWEN 4 Preview IS INSANE! First Look at Qwen 4 Max & 27B! Greatest Open Model Ever! | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 559 | 120 |
| 865 | AI Can't Make Up a Number It Can't Look Up - Vinoo Ganesh, Kepler | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 177 | 111 |
| 866 | How to Get Frontier Coding Results at 70% Lower Cost - Nouha Dziri, Cohere | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 138 | 100 |
| 867 | How Agents Cut Hour-Long Data Checks to 5 Minutes - Amol Kapoor & Clifford Ressel, Nori Ag | video | AI and Software / Agents & Harness Engineering | AI and Software / AI Strategy & Forward-Deployed | candidate | 152 | 99 |
| 868 | Microslop strikes again | video | News | News | same | 128 | 104 |
| 869 | Our reaction to Brazil GP practice | podcast_episode | News | News | same | 255 | 104 |
| 870 | Your AI Agent Is Hiding Its Mistakes From You - Ben Holmes, Warp | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 148 | 100 |
| 871 | The components of agent memory | article | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 151 | 102 |
| 872 | Meta VR Glasses: What Vision Pro 2 COULD Have Been! | video | Gadgets and Technology | Gadgets and Technology | same | 164 | 103 |
| 873 | VFX Artists React to Bad & Great CGi 250 [EXTENDED CUT] | video | Visual Effects | Visual Effects | same | 162 | 89 |
| 874 | Your Old Prompts Are Making Claude Worse - Lance Martin, Anthropic | video | AI and Software / Memory & Context Engineering | AI and Software / Memory & Context Engineering | same | 163 | 126 |
| 875 | How We Mapped a 35-Million-Line Mainframe in 4 Days - Stephen Chin, Neo4j & Neeraj Deshmuk | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 158 | 142 |
| 876 | The Horrors of the Wizard War \| Arma 3 | video | Humor | Humor | same | 136 | 133 |
| 877 | How to Remove Music from Your AI Videos (Easy Tutorial) | video | AI and Software / Generative Media | Film and Video | jev | 175 | 102 |
| 878 | The New Cinematic AI Film Workflow (What Actually Works) | video | AI and Software / Generative Media | Film and Video | jev | 160 | 106 |
| 879 | you need to use Herdr RIGHT NOW!! | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 174 | 101 |
| 880 | I Just Built a Self-Improving AI OS (Inspired by Harness²) | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 268 | 105 |
| 881 | OpenAI’s nameless model just changed the odds of P = NP... | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 204 | 88 |
| 882 | Grimes Interview (Ft. Ivy Wolk) | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 161 | 117 |
| 883 | Sword World Looks Simple. It Really Isn't | video | Tabletop RPG | Tabletop RPG | same | 126 | 113 |
| 884 | Son Of A Dungeon: The Final Season - Teaser | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 176 | 105 |
| 885 | The end of git? OpenAI CTO on the future of coding. | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 170 | 103 |
| 886 | Everyone Hates Electron. So Why Is It Still So Popular? | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 194 | 134 |
| 887 | Instagram Wants to be YouTube Now? | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 136 | 166 |
| 888 | When We Can Do Anything, Do We Still Know What We Want? — Ryo Lu, ex-Cursor \| AI Engineer  | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 319 | 85 |
| 889 | Service, Suffrage, and Starship Troopers | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 156 | 103 |
| 890 | AREX-2 - Harness or Model: Who Should Run the Loop? | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 158 | 109 |
| 891 | Why the Tech Right Lost Big This Week | podcast_episode | News | News | same | 198 | 98 |
| 892 | From prompt to panel: AI-generated visualizations in Kibana | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 131 | 108 |
| 893 | Chuck Schumer on Governing With (Or Without) Trump | podcast_episode | News | News | same | 178 | 98 |
| 894 | 7 Things Your AI Coworker Needs - Philipp Schmid, Google DeepMind | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 147 | 93 |
| 895 | Your AI Isn't the Advantage. Your Judgment Is - Sid Pednekar | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 195 | 152 |
| 896 | HUGE Claude Sonnet 6 LEAK, Anthropic's SECRET Fable 6?! GPT-6.2 Astra TODAY, & More! AI NE | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 138 | 151 |
| 897 | Your AI Agent Keeps Making the Same Mistakes - Sparsh Jain, CentralAgent AI | video | AI and Software / Memory & Context Engineering | AI and Software / Agents & Harness Engineering | jev | 165 | 123 |
| 898 | Ghostty's Creator Just Launched a New Terminal (Rex) | video | AI and Software / Software Engineering & DevOps | AI and Software / Software Engineering & DevOps | same | 163 | 120 |
| 899 | The Future of Video Production is Here! | video | AI and Software / Generative Media | Film and Video | jev | 286 | 100 |
| 900 | well this is bad | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 147 | 103 |
| 901 | 427 - Arcana Unleashed: Deadfall | podcast_episode | Tabletop RPG | Tabletop RPG | same | 136 | 105 |
| 902 | Skaldova Season 2 - Ep. 6: The Island in the Pond | podcast_episode | Tabletop RPG | Tabletop RPG | same | 127 | 102 |
| 903 | AI Agents Will Upend Investing Even More Than Coding - Frank Long, Coatue | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 164 | 109 |
| 904 | What did Baudrillard think about The Matrix? | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 301 | 102 |
| 905 | Stop Giving Your AI Agents API Keys - Kim Maida, Keycard & Mason Egger, Temporal | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 173 | 129 |
| 906 | How Netflix Evaluates AI When There's No Right Answer - Cameron Wolfe, Netflix | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 147 | 92 |
| 907 | The Revolution That Almost Destroyed the Soviet Empire | video | History | History | same | 140 | 109 |
| 908 | SaltEMike Reacts to Roadmap Roundup and More... | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 153 | 122 |
| 909 | “Tesla Hater” Finally Tries Full Self Driving | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 184 | 103 |
| 910 | Grimes Preview Clip \| Gods Don’t Give Gifts (2026) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 155 | 102 |
| 911 | Star Citizen 4.11 is NO MORE | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 158 | 101 |
| 912 | Kimi K3.1 weights OUT, open source computer use, SOTA image model, science model, Pika H3: | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 199 | 105 |
| 913 | Ripple 65B: A Chip Design Lab Just Beat Every US Open Model | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 169 | 171 |
| 914 | ComfyUI Image Size Explained: Empty Latent Image, Aspect Ratio and Batch Size | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 133 | 143 |
| 915 | Why Is Iran Covered In Holes? | video | History | History | same | 212 | 86 |
| 916 | Opus 5.5 Designed This Robot. I Just Built It. (And It WORKS!) | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 162 | 164 |
| 917 | Deepseek Just Released The Greatest Claude Code Workflow Ever | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 130 | 90 |
| 918 | The Breen Raid on Earth | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 143 | 102 |
| 919 | Don't Buy 3rd Party Ships! | video | News | Science Fiction and Fantasy | candidate | 199 | 205 |
| 920 | The Voters Who Flipped Congress | podcast_episode | News | News | same | 225 | 119 |
| 921 | Why Waiting for the Next AI Model Can Pay Off - John Stecher, Blackstone & Scott Worland,  | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 192 | 113 |
| 922 | Every AI Business Ranked from Worst to Best | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 279 | 128 |
| 923 | How We Took an AI Agent From 41% to 97% Accurate - Milind Sunil Shah, Brainbase Labs | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 166 | 125 |
| 924 | AI BOOM ENDING?! Calls to PAUSE AI, GPT-6.2 Astra & Sol LEAKED, Fable 5.5 & Gemini 4! AI N | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 157 | 157 |
| 925 | Stop Making Your Customers Click Approve - Emil Chetty, Wise | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 111 | 99 |
| 926 | TypeScript Got Ported To Rust... And It's 3x Faster Than Go | video | AI and Software / Coding Agents & Software Factories | AI and Software / Software Engineering & DevOps | candidate | 145 | 110 |
| 927 | No AI, No Search | video | News | AI and Software / AI News & Launches | candidate | 142 | 118 |
| 928 | Our Smaller Model Beat Opus on Finance Tasks - Alexander Shevchenko, Ramp | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / Models, Training & Research | candidate | 263 | 101 |
| 929 | AI Labs Will Trap You or Replace You - Dillon Rolnick, Nous Research | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 166 | 137 |
| 930 | The Back Row: An Audio Drama | podcast_episode | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 152 | 105 |
| 931 | Robots Will Be Trained on Video Games - Pim de Witte, General Intuition | video | AI and Software / Robotics & Physical AI | AI and Software / Robotics & Physical AI | same | 153 | 138 |
| 932 | DnD one-shots that NAIL adventure design | video | Tabletop RPG | Tabletop RPG | same | 165 | 110 |
| 933 | How Ford Took Over Drag Racing | podcast_episode | History | History | same | 154 | 103 |
| 934 | Our 2026 Brazil GP predictions | podcast_episode | Lifestyle | News | candidate | 170 | 175 |
| 935 | Top 15 Tricks for INSTANTLY Better Claude Designs | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 178 | 104 |
| 936 | It's happening... | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 186 | 100 |
| 937 | Good PC Deals Still Exist! | video | Gadgets and Technology | Gadgets and Technology | same | 157 | 109 |
| 938 | Best Starships for the Apocalpyse | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 156 | 114 |
| 939 | Elon's AI Agent Has a Massive Cost Problem | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 144 | 139 |
| 940 | What is the Future of IDEs | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 230 | 100 |
| 941 | Caves of Chaos and Keep in the Heroes of the Borderlands 5.5 Starter Set! | podcast_episode | Tabletop RPG | Tabletop RPG | same | 158 | 103 |
| 942 | #266. D&D Beyond's WORST Feature Fixed? | podcast_episode | Tabletop RPG | Tabletop RPG | same | 175 | 319 |
| 943 | A Landslide Victory for Democrats | podcast_episode | News | News | same | 150 | 184 |
| 944 | Don't Approve the AI Model. Approve the App - Doneyli De Jesus, Langfuse | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 248 | 136 |
| 945 | OpenAI's NEW GPT-ADA! GPT-6.2 Astra is Fable 5.5 Level?! Hy4 IS OUT, DeepSeek V5, & More!  | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 236 | 117 |
| 946 | Why Datasite Stopped Building Its Own Parsing - Adit Abraham, Reducto & Raj Bakhru, Datasi | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 220 | 348 |
| 947 | Building the AI Agent Is Easy. Proving It's Safe Isn't - Jonathan Osborne, NatWest | video | AI and Software / Evals & Observability | AI and Software / Evals & Observability | same | 155 | 400 |
| 948 | Anthropic’s business is insane | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI News & Launches | candidate | 161 | 144 |
| 949 | By R.L. Stine | video | Humor | Humor | same | 145 | 113 |
| 950 | Why AI Makes You 100x Faster but Not Your Company - Mitchell Troyanovsky, Basis | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 151 | 103 |
| 951 | Nate Silver On What the Polls Say — And What His Gut’s Telling Him \| The Ezra Klein Show | video | News | News | same | 154 | 211 |
| 952 | Why Trump Is Losing Young Men | video | News | News | same | 148 | 105 |
| 953 | Fate of the Galaxy - The BEST NEW Star Wars Game Is FREE! | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 236 | 133 |
| 954 | Claude 2.0 Is Here. EVERYTHING in 15 Minutes | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 315 | 99 |
| 955 | Without Caching, Your AI Agent Costs 10x More - George Cameron, Artificial Analysis | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Agents & Harness Engineering | jev | 186 | 99 |
| 956 | North Korea stole $6.3 billion... and that’s not even the worst part | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 175 | 151 |
| 957 | Which MiniMax H3 model should you use? | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 160 | 101 |
| 958 | D&D: World of Warcraft Surprised Me | video | Tabletop RPG | Tabletop RPG | same | 186 | 88 |
| 959 | You don't need software anymore... | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 168 | 101 |
| 960 | MiniMax H3 in ComfyUI \| Character Swap, Talk, Sing & Timeline (Ep41) | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 130 | 84 |
| 961 | The RPG companies that took on D&D in the 1990s | video | Tabletop RPG | Tabletop RPG | same | 136 | 111 |
| 962 | The First Apex Predator on Land | video | History | Film and Video | jev | 134 | 84 |
| 963 | Mexico GP Driver Ratings | podcast_episode | Lifestyle | News | candidate | 168 | 192 |
| 964 | You've Never Lost $19 Billion. So Why Are You Playing It Safer Than Zuckerberg? | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 165 | 85 |
| 965 | NEW DeepSeek Harness - Super Agent! | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 161 | 102 |
| 966 | OLED iPad Mini is The Most Apple Product They've Ever Appled | video | Gadgets and Technology | Gadgets and Technology | same | 213 | 100 |
| 967 | The Ultimate Guide to Kling 4.0 | article | AI and Software / Generative Media | AI and Software / Generative Media | same | 196 | 121 |
| 968 | A Guide to Election Night 2026 | podcast_episode | News | News | same | 144 | 98 |
| 969 | Make Your AI Agents Predictable With Graph Engineering - Zachary Blumenfeld, Neo4j | video | AI and Software / Agents & Harness Engineering | AI and Software / Agents & Harness Engineering | same | 164 | 97 |
| 970 | Your AI Agents Shouldn't Care Where They Run - Nikhil Harithas, Factory | video | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | candidate | 178 | 126 |
| 971 | Better Search Took This AI Agent From 36% to 98% Accuracy - Aamir Shakir, Mixedbread | video | AI and Software / Search, RAG & Vector DBs | AI and Software / Search, RAG & Vector DBs | same | 153 | 86 |
| 972 | Anthropic's RSI Breakthrough?! NEW Fable 5.5 Checkpoint, NEW GPT, DeepSeek Harness, & More | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 131 | 105 |
| 973 | Time for a Rebrand | video | News | AI and Software / AI News & Launches | candidate | 157 | 83 |
| 974 | You Can't Tell What's Real Anymore. Here's What Comes Next - Cristóbal Valenzuela, Runway | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 130 | 99 |
| 975 | Your Company Should Train Its Own AI Models - Will Brown, Prime Intellect | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 161 | 103 |
| 976 | Florida Learjet Crash - Second by Second 3D Replay with ATC audio \| God's Eye View | video | Visual Effects | News | candidate | 125 | 127 |
| 977 | My F-You To Sam Altman | video | AI and Software / Inference & GPU Infrastructure | AI and Software / Inference & GPU Infrastructure | same | 168 | 106 |
| 978 | How our agent skills research, build, and test a complete Elastic integration | article | AI and Software / Coding Agents & Software Factories | AI and Software / Agents & Harness Engineering | jev | 150 | 95 |
| 979 | Debug a Slow Node.js App with OpenTelemetry, Elastic and AI | video | AI and Software / Software Engineering & DevOps | AI and Software / Evals & Observability | jev | 364 | 107 |
| 980 | The Most Insane AI Film You'll See Today (Planet Hell) | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 191 | 150 |
| 981 | Investigating Jared Kushner's Empire of Fraud & Corruption | video | News | News | same | 157 | 102 |
| 982 | Insane GitHub Repos To Actually 10x Claude Video Editing | video | AI and Software / Generative Media | AI and Software / Generative Media | same | 165 | 102 |
| 983 | Normal-Looking Photos With Horrifying Backstories | video | History | History | same | 156 | 100 |
| 984 | Dory - NVIDIA's Looped Transformer | video | AI and Software / Models, Training & Research | AI and Software / Models, Training & Research | same | 127 | 109 |
| 985 | A Political Rebellion in the Rio Grande Valley | podcast_episode | News | News | same | 152 | 86 |
| 986 | A Valid Key Let an AI Agent Delete Production - Sagar Batchu, Speakeasy | video | AI and Software / Security & AI Safety | AI and Software / Security & AI Safety | same | 219 | 167 |
| 987 | AI Writes Code Faster Than Your Team Can Review It - Andrew Norrish, Sourcegraph | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 148 | 142 |
| 988 | HUGE CLAUDE MYTHOS 5.5 LEAK! Fable 5.5 INSANE, GPT-6.2 Astra, Gemini 4 Xenon & Carbon-H! A | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 194 | 152 |
| 989 | Your AI Pilots Won't Move the P&L. Here's What Will - Adam Nahari, Apollo | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 147 | 144 |
| 990 | I Don't Fear AI Slop. I Fear Untold Stories - Zack Proser, WorkOS | video | AI and Software / Automation & No-Code AI | AI and Software / Automation & No-Code AI | same | 198 | 104 |
| 991 | Mexico GP Race Review | podcast_episode | News | News | same | 173 | 140 |
| 992 | The Alien Bounty Hunter of Star Citizen | video | Humor | Science Fiction and Fantasy | jev | 147 | 116 |
| 993 | I Made a Fruit Fly Review My Code - Nick Nisi, WorkOS | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 144 | 98 |
| 994 | Answer the Call - Talking Gifting Changes...Does this Kill the Grey Market? | video | Science Fiction and Fantasy | Science Fiction and Fantasy | same | 154 | 107 |
| 995 | These 5 Words Cost 12% of Your Claude Code Usage | video | AI and Software / Coding Agents & Software Factories | AI and Software / Coding Agents & Software Factories | same | 164 | 125 |
| 996 | We did VFX for Curry Barker's New Horror Short! (Mama Bear) | video | Visual Effects | Visual Effects | same | 165 | 109 |
| 997 | Salesforce Just Helped Microsoft. You're Picking The Winner Of A Trillion-Dollar Fight. | video | AI and Software / AI Strategy & Forward-Deployed | AI and Software / AI Strategy & Forward-Deployed | same | 154 | 131 |
| 998 | GTA 6 on PC May be Coming Sooner than We Thought | video | AI and Software / AI News & Launches | AI and Software / AI News & Launches | same | 183 | 102 |
| 999 | The World's First Fitness Resort ($40M) | video | Lifestyle | Lifestyle | same | 305 | 103 |
| 1000 | Want to Enjoy Music More? Go For a Run. | podcast_episode | Lifestyle | Lifestyle | same | 156 | 100 |

</details>
