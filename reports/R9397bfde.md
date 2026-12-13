# Design a scalable cross-platform anti-cheat

A cross-platform anti-cheat system can be designed as a **lightweight client evidence agent** plus **server-authoritative enforcement** with **layered detection (integrity/telemetry + server rules + behavioral ML)**, and then scaled with **partitioned ingestion + stateful stream scoring** to support **~1 million concurrent users**. This architecture is consistent with major vendor trust boundaries (e.g., Riot’s split between user-mode client and kernel-mode driver, and server-enforced outcomes) and supports the goal of **>98% true-positive** and **<2% false-negative**—but that performance bound must be proven with a **latency-aware, episode-based evaluation** and a **reproducible lab/CI test methodology**. It is lightweight because the client runs **only during the protected game session** and sends **bounded, rate-limited telemetry batches**, while the server performs the expensive parts of inference and verification. The result is an enforcement workflow that can start with softer actions and escalate only when confidence is high, reducing false positives while protecting competitive integrity.  

## Build a trust-boundary architecture with evidence-first enforcement

The system follows a common pattern: a **local integrity/telemetry agent** produces evidence, while the **server decides** enforcement actions and the backend manages sanctions workflows. Riot Vanguard is publicly described as **three cooperating components (client, driver, platform)** where the client handles in-game detections and the kernel driver validates memory/system state to ensure the client isn’t tampered with ([Riot Games](https://www.riotgames.com/en/news/a-message-about-vanguard-from-our-security-privacy-teams)). Vanguard’s trust model is enforced at runtime so the client does not treat a machine as trusted unless it recognizes the driver, and the driver runs at startup to prevent early cheat loading ([Riot Games](https://www.riotgames.com/en/news/a-message-about-vanguard-from-our-security-privacy-teams)). Meanwhile, EAC describes a split where **detection is separated from enforcement** and **appeals go through the publisher or EAC’s appeal path**, making the publisher the final authority for account actions ([Easy Anti-Cheat](https://www.easy.ac/ai-info)). BattlEye likewise exposes server-side ban-list controls, reinforcing that enforcement is an operator-controlled backend workflow rather than purely local punishment ([BattlEye documentation](https://www.battleye.com/support/documentation/)).  

The cross-platform design uses a **platform-agnostic core** with **platform-specific client modules**. This is necessary because kernel/low-level integrity checks are not uniformly available: EAC explicitly supports **Windows, Mac, Linux, and Steam Deck** and **does not support Android or iOS** ([Easy Anti-Cheat](https://www.easy.ac/ai-info)). Epic’s anti-cheat interfaces similarly indicate support gaps for **Linux ARM64, Android, iOS, and console** in specific modes ([Epic Online Services anti-cheat interfaces](https://dev.epicgames.com/docs/epic-online-services/trust-and-safety/anti-cheat-interfaces/using-anti-cheat)). To keep the system general-purpose, the server must therefore be able to catch high-impact cheats even when client deep integrity is unavailable, by relying more on **server-side validation** and **behavioral evidence**.  

### High-level architecture diagram

```text
                    (untrusted client)
+---------------------------------------------+
| Game Client (per OS/platform)              |
|                                             |
|  [Integrity/Attestation Module]           |
|   - session-start checks (where allowed)  |
|   - known-cheat signature / tamper flags  |
|   - minimal runtime sampling (event-driven)|
|                                             |
|  [Telemetry Collector]                    |
|   - ring buffer + batching                |
|   - attach session/match/player binding   |
+--------------------------+------------------+
                           |
                           | signed evidence + telemetry
                           | (rate-limited batches)
                           v
+--------------------------+------------------+
| Ingestion Gateways                         |
| - schema validation, dedupe keys           |
| - normalize timestamps, version tagging   |
+--------------------------+------------------+
                           |
                           v
+--------------------------+------------------+
| Telemetry Broker (partitioned)           |
| - topic(s) by event domain                |
| - partition key: (region, match_id)      |
+--------------------------+------------------+
                           |
                           v
+--------------------------+------------------+
| Stream Scoring (stateful)                |
| - pre-filter rules                        |
| - shot-window & movement feasibility ML   |
| - evidence fusion + confidence            |
+--------------------------+------------------+
                           |
          "match-time actions"     "risk flags"
                           |                |
                           v                v
+--------------------------+--+       +---+----------------------+
| Enforcement API / Triage  |       | Raw Events -> S3 DataLake|
| - kick/quarantine steps    |       | (for offline replay)     |
| - audit trail for appeals  |       +----------------------------+
+--------------------------+--+
                           |
                           v
+--------------------------+------------------+
| Offline Investigation & Training          |
| - re-score using trace bundle            |
| - human review for ambiguous cases      |
| - retrain/threshold calibration          |
+--------------------------+------------------+
                           |
                           v
+--------------------------+------------------+
| Sanctions Backend (publisher-controlled)|
| - account/device correlation            |
| - appeal workflow                         |
+---------------------------------------------+
```

### Client module lightweight plan (what runs where)

| Component | Where it runs | What it does | Why it stays lightweight |
|---|---|---|---|
| Session-scoped integrity checks | Client | Presence/tamper indicators; where deep integrity exists, validate local state via allowed mechanisms (PC) | Uses “run only while the game runs” lifecycle to avoid always-on impact ([Easy Anti-Cheat](https://www.easy.ac/ai-info)) |
| Integrity depth (optional) | Client (PC-like platforms only) | Stronger checks such as driver-recognition/runtime trust gating | Follows the “client + driver + platform” trust model pattern ([Riot Games](https://www.riotgames.com/en/news/a-message-about-vanguard-from-our-security-privacy-teams)) |
| Event-driven telemetry | Client | Small evidence events (aim/movement/hit validation inputs, attestation flags), batched and signed | Bounded collection with sampling and batching; EAC explicitly describes collecting **limited technical data while the game runs** ([Easy Anti-Cheat](https://www.easy.ac/ai-info)) |
| Match-time scoring & verification | Server/stream processing | Rules + windowed behavioral ML + evidence fusion | Offloads heavy compute; uses authoritative server state and shot/movement feasibility checks (see next section) |
| Sanctions and appeals | Backend (publisher workflow) | Kick/suspension/ban decisions and appeal handling | Detection is separated from enforcement in vendor patterns ([Easy Anti-Cheat](https://www.easy.ac/ai-info)) |

### Implementation outline (phased delivery)

| Phase | Deliverable | Key outputs needed to hit <2% FN |
|---|---|---|
| 1. Core evidence protocol | Cross-platform evidence schema + signing + session binding | Reproducible trace bundles for offline re-scoring (OpenTelemetry trace/event model) ([OpenTelemetry trace data model](https://opentelemetry.io/docs/specs/otel/trace/data-model/)) |
| 2. Server authoritative validation | Movement/combat feasibility checks + latency-aware windowing | “Teleport/speed/flying” and “combat feasibility” checks defined as server continuous validation ([OWASP Games Security Framework](https://github.com/OWASP/www-project-gamesec-framework/blob/main/OGSF.md)) |
| 3. Behavioral ML scoring | Shot-window features + sequence/window classification | Features tied to shot-time kinematics (“pitch/yaw around firing”) as in VACnet-style approaches ([PC Gamer on VACnet](https://store.steampowered.com/oldnews/?appgroupname=Ricochet&appids=10,80,30,40,60&feed=pcgamer&headlines=0)) |
| 4. Enforcement workflow | Graduated actions + audit trail | Mitigate false positives using “soft then hard” actions (BattlEye and Riot penalty tiers) ([BattlEye FAQ](https://www.battleye.com/support/faq/), [Riot LoL penalties](https://support.riotgames.com/en-us/league-of-legends/penalties/league-of-legends-suspension-ban-faq)) |
| 5. Scalability & SLOs | Partitioned ingestion + near-real-time stream scoring | Streaming backpressure control and operational lag monitoring (Kafka/Flink) ([Kafka monitoring](https://kafka.apache.org/38/operations/monitoring/), [Flink backpressure](https://nightlies.apache.org/flink/flink-docs-stable/docs/ops/monitoring/back_pressure/)) |
| 6. Prove error bounds in a lab | Reproducible evaluation harness and CI regression | Episode-based FN/TP with latency tolerance and confidence intervals (binomial/Clopper–Pearson) ([SAS Clopper–Pearson](https://support.sas.com/documentation/cdl/en/statug/66103/HTML/default/statug_freq_details37.htm)) |

## Use a layered detection pipeline built around cheat evidence

To achieve **very low false negatives (<2%)**, the pipeline should not rely on one detector. Academic and practical sources describe that cheat detection benefits from **layered ensembles** that include integrity/signature signals, server-side behavioral validation, and ML/heuristics based on gameplay patterns ([CheckMATE ’24](https://tomchothia.gitlab.io/Papers/AntiCheat2024.pdf#page=4)). This matters because some cheats evade client-side signatures and require behavioral detection rather than byte-pattern matching alone ([Anti-Cheat: Attacks and the Effectiveness of Client-Side Defences](https://tomchothia.gitlab.io/Papers/AntiCheat2024.pdf#page=4)).  

### Cheat classes and the signals you must cover

Competitive FPS cheat classes addressed by this design map to server-derivable telemetry and feasibility checks. Information-advantage cheats like **ESP/wallhacks** are described as extracting internal memory/rendering data to display opponents through walls ([CheckMATE ’24](https://tomchothia.gitlab.io/Papers/AntiCheat2024.pdf#page=3)). Aimbots and their variants automate aiming (including “silent aim” patterns) and are a major FPS cheat class ([CheckMATE ’24](https://tomchothia.gitlab.io/Papers/AntiCheat2024.pdf#page=3)). Triggerbots fire automatically when the crosshair passes over hitboxes ([OWASP Games Security Framework](https://github.com/OWASP/www-project-gamesec-framework/blob/main/OGSF.md)). Movement/combat rule-breaking such as **speed hacks/teleport/flying** and network disruptions such as **lag switch** should be detectable by continuous server validation and combat action feasibility checks ([OWASP GSF](https://github.com/OWASP/www-project-gamesec-framework/blob/main/OGSF.md)).  

### Pipeline stages (pre-filter → candidate scoring → verification → confidence → enforcement)

A production-friendly cascade matching the evidence-first architecture is:

**Stage 0: Session hardening and trust gating (client-side evidence integrity, not enforcement).** The client’s job is to provide evidence that it has not been tampered with, where platform support allows. Riot’s public trust model illustrates the idea of runtime trust gating and validating memory/system state via a driver ([Riot Games](https://www.riotgames.com/en/news/a-message-about-vanguard-from-our-security-privacy-teams)). When deep integrity is unavailable on a platform, this stage reduces to lightweight attestation-like markers plus stronger server-side verification.

**Stage 1: Pre-filter (cheap, low-latency rules).** Use “hard rule violated” outputs to rapidly eliminate obvious cheating families. Examples include server checks for continuous movement feasibility (teleport/speed/flying) and combat feasibility (range, rate of fire, line-of-sight) described in OWASP guidance as continuously validating server-side state and combat-related actions ([OWASP GSF](https://github.com/OWASP/www-project-gamesec-framework/blob/main/OGSF.md)). These checks run continuously and produce candidate windows rather than immediate bans.

**Stage 2: Candidate scoring (windowed ML/heuristics).** For aim/trigger automation and stealthy aimbot variants, compute shot-centered features over short time windows. VACnet-style coverage describes using **pitch/yaw degree measurements** about **~0.5 seconds before** and **~0.25 seconds after** a shot, plus shot context including hit outcome ([PC Gamer on VACnet](https://store.steampowered.com/oldnews/?appgroupname=Ricochet&appids=10,80,30,40,60&feed=pcgamer&headlines=0)). An FPS-specific feature set for detecting aiming automation also references time-to-hit and hit ratio as discriminating human-player features ([Aim Low, Shoot High (EuroSec ’20)](https://intellisec.de/research/aimbots/2020a-eurosec.pdf#page=1)). These shot-window features form a per-window “risk score” for aimbot/triggerbot families and related recoil/spread manipulation patterns.

**Stage 3: Verification (cross-signal consistency checks).** Verification recomputes a more selective set of features and checks evidence consistency across modalities. The intent is to reduce false negatives caused by single-signal blind spots, while also keeping the system auditable for appeals. Server-side verification approaches using reasoning about client-to-server message sequences are described in academic work as using constraint solving to determine if sequences can be explained by valid inputs ([ACM paper: Server-Side Verification of Client Behavior](https://reitermk.github.io/papers/2011/TISSEC3.pdf#page=1)). In practice for FPS, this becomes “does the observed action sequence fit server physics and server-side visibility/rate constraints?”

**Stage 4: Confidence scoring and escalation decisions.** A calibrated confidence score gates enforcement. The general problem of FP vs FN tradeoffs in production is treated as cost-sensitive thresholding in industry presentations ([GDC 2025 slides](https://media.gdcvault.com/gdc2025/Slides/Hein_Bettina_Developing_A_Stats-Based.pdf#page=33)). The system should output an explicit “recommended action” with an audit record, and it should use escalation to reduce the risk of punishing bona fide players. BattlEye states it may kick rather than ban for certain suspicious tools and supports overlays unless blocked, illustrating a graduated action concept ([BattlEye FAQ](https://www.battleye.com/support/faq/)). Riot’s documented penalty philosophy includes warnings before escalation and tiered sanctions, which can be mirrored in a multiplayer FPS ([Riot LoL penalties](https://support.riotgames.com/en-us/league-of-legends/penalties/league-of-legends-suspension-ban-faq)).  

**Stage 5: Enforcement and appeals.** Match-time enforcement can quarantine suspicious players to protect competitive integrity, while account-level actions remain publisher-controlled. This aligns with EAC’s separation between detection and enforcement and appeals routing ([Easy Anti-Cheat](https://www.easy.ac/ai-info)) and with VAC’s server-participation enforcement logic ([Steam Support: VAC](https://help.steampowered.com/en/faqs/view/571A-97DA-70E9-FF74)). If using Steamworks banning infrastructure, developers can use Valve’s “game bans” infrastructure rather than building everything from scratch ([Steamworks anti-cheat and game bans](https://partner.steamgames.com/doc/features/anticheat)).  

### Why this pipeline targets <2% false negatives (and not just high recall)

The key anti-FN principle is that cheating attempts should be detectable by multiple independent routes. Layering integrity signals with server-side feasibility validation and windowed behavioral features reduces the chance that a single evasion technique drives FN upward. This approach follows the general ensemble rationale that signature checks fail against obfuscated/private cheats while behavioral detection can still identify cheating via performance/behavior ([CheckMATE ’24](https://tomchothia.gitlab.io/Papers/AntiCheat2024.pdf#page=4)). For continuous/temporal detection, evaluation and decision windows must be latency-aware because “late detection” effectively behaves like a miss in user experience; evaluation metrics should therefore account for timing ambiguity ([SoftED](https://arxiv.org/abs/2304.00439)).  

## Scale to ~1M concurrent users with partitioned telemetry and bounded client overhead

### Scalable ingestion and scoring topology

To support ~1M concurrent users, the anti-cheat backend must handle high event volume reliably, preserve ordering where it matters, and avoid duplicate scoring. A practical pattern is “broker + stateful stream processing,” where per-entity partitioning ensures ordering within partitions and parallelism across partitions. Kafka partitions provide **ordering within a partition** and distribute load across consumers, so using a partition key like match_id enables parallel per-match state computation ([Kafka documentation](https://kafka.apache.org/20/documentation/)). Kafka’s idempotent delivery option supports non-duplicating retries at the producer layer (`enable.idempotence=true`) ([Kafka producer config](https://kafka.apache.org/32/configuration/producer-configs/)). Exactly-once processing can be built with transactional patterns and `read_committed` semantics ([Kafka design / EOS](https://kafka.apache.org/44/design/design/), and related exactly-once delivery discussions).  

Backpressure must be handled end-to-end so that detection latency stays within an SLO. Flink explicitly propagates backpressure upstream when sinks slow down ([Flink backpressure monitoring](https://nightlies.apache.org/flink/flink-docs-stable/docs/ops/monitoring/back_pressure/)). Kafka operational guidance recommends monitoring consumer lag and message/byte rates to detect ingestion/processing slowness ([Kafka monitoring](https://kafka.apache.org/38/operations/monitoring/)).  

### Near-real-time vs offline enforcement split (Lambda-style)

A Lambda split supports low-latency match-time actions and higher-cost offline investigation. Lambda architecture explicitly separates **speed (real-time)** from **batch (offline)** processing ([AWS Lambda architecture whitepaper](https://d0.awsstatic.com/whitepapers/lambda-architecure-on-for-batch-aws.pdf#page=5)). For anti-cheat, the speed layer performs detection scoring that affects competitive integrity during the match, while the batch layer performs replayable, higher-cost investigations and model/training updates.

### Client overhead strategy (how to stay lightweight)

Client overhead stays low by design constraints consistent with vendor descriptions: EAC states it runs **only while a protected game runs** and collects **limited technical data while the game runs** ([Easy Anti-Cheat](https://www.easy.ac/ai-info)). Vanguard supports an on-demand “Pre-Check” lifecycle where it launches when starting a game and shuts down after gameplay ends ([Riot Support: Vanguard Pre-Check](https://support.riotgames.com/zh-tw/riot/performance/vanguard-pre-check)). For this design, the client evidence agent should therefore be session-scoped, event-driven, and strictly rate-limited. The client should never run continuous high-cost ML inference; it should compute only cheap integrity/tamper indicators and send small evidence events that are already needed for gameplay. Behavioral ML scoring and verification are performed server-side using authoritative or reconstructible game data, consistent with the general idea of server-executed behavioral detection to reduce bypass risk ([CheckMATE ’24, server-executed behavioral detection](https://tomchothia.gitlab.io/Papers/AntiCheat2024.pdf#page=4)).  

## Estimate July-2025 cloud costs and define a reproducible <2% FN test

### Cost model (AWS pricing references, July 2025 numbers used)

Below is a worksheet-style **AWS-based** cost model using the unit prices in the provided sources. Costs are computed for two paths: (a) match-time detection/scoring and (b) offline investigation. Unit prices come from AWS pricing pages captured in the provided materials, but some sources note that the exact “July 2025 effective-date snapshot” cannot be proven from the extracted content; the model assumes these unit rates apply as shown.

**Unit prices used (from cited sources):** Kinesis Data Streams ingest **$0.08/GB** and retrieval **$0.04/GB** ([Amazon Kinesis Data Streams Pricing](https://aws.amazon.com/kinesis/data-streams/pricing/?nc1=h_ls)). Kinesis S3 delivery (ODS) is **$0.0275/GB** ([Amazon Kinesis Data Streams Pricing](https://aws.amazon.com/kinesis/data-streams/pricing/?nc1=h_ls)). DynamoDB Standard example writes are **$0.625 per million writes**, and storage beyond 25GB is **$0.25/GB-month** in the example ([Amazon DynamoDB Pricing](https://aws.amazon.com/dynamodb/pricing/)). S3 “S3 Tables - Standard” storage is **$0.0265/GB-month** for the cited tier ([Amazon S3 Pricing](https://aws.amazon.com/s3/pricing/)). SageMaker serverless inference is charged as **$0.000040 per second** (example) and **$0.016 per GB in or out** ([Amazon SageMaker AI Pricing](https://aws.amazon.com/sagemaker/ai/pricing/)). AWS Managed Service for Apache Flink is priced at **$0.11 per KPU-hour** (US East example) and charges storage at **$0.10 per GB-month**, with **50GB app storage per KPU** in the captured snippet ([Amazon Managed Service for Apache Flink pricing](https://aws.amazon.com/managed-service-apache-flink/pricing/); [Flink pricing snippet](https://aws.amazon.com.cdn.amazon.com/managed-service-apache-flink/pricing/?loc=3&nc=sn)). Athena is modeled at **$5/TB scanned** ([Amazon Athena Pricing](https://aws.amazon.com/athena/pricing/?did=ap_card)). Internet egress is modeled using **$0.09/GB for first 10TB/month** (snippet from EC2 data transfer section) ([EC2 on-demand pricing data transfer snippet](https://aws.amazon.com/ec2/pricing/on-demand-backup/)).  

#### Workload assumptions used to compute monthly GB and request volume
The following assumptions are those used in the provided workload section: **1,000,000 concurrent users**, **30%** in active matches, **10 players/match**, **30-minute matches**, and a match-start rate derived from these assumptions leading to **43,200,000 matches/month**. Telemetry is sampled/aggregated to **0.02 events/sec/player**, with **300 bytes/event**, and raw telemetry stored for **7 days** for offline investigation. Match-time ML inference is modeled as **1 inference per match**. These assumptions produce a total telemetry ingest volume of about **4.34 TB/month** (≈ 4,340 GB/month).  

#### (a) Match-time detection path (monthly)
Using the unit prices above, the match-time monthly cost components are:

| Component | Formula using cited unit rates | Result (base assumptions) |
|---|---|---:|
| Kinesis ingest | 4,340 GB × $0.08/GB ([Kinesis pricing](https://aws.amazon.com/kinesis/data-streams/pricing/?nc1=h_ls)) | $347.20 |
| Kinesis retrieval | 4,340 GB × $0.04/GB ([Kinesis pricing](https://aws.amazon.com/kinesis/data-streams/pricing/?nc1=h_ls)) | $173.60 |
| Kinesis → S3 delivery (ODS) | 4,340 GB × $0.0275/GB ([Kinesis pricing](https://aws.amazon.com/kinesis/data-streams/pricing/?nc1=h_ls)) | $119.35 |
| Flink compute | KPU × 720 hours × $0.11/KPU-hour ([Flink pricing](https://aws.amazon.com/managed-service-apache-flink/pricing/)) | Assumption-based: see below |
| Flink app storage | (KPU × 50GB) × $0.10/GB-month ([Flink snippet](https://aws.amazon.com.cdn.amazon.com/managed-service-apache-flink/pricing/?loc=3&nc=sn)) | $30.00 (base) |
| DynamoDB writes | (43.2M writes / 1,000,000) × $0.625 ([DynamoDB pricing](https://aws.amazon.com/dynamodb/pricing/)) | $27.00 |
| SageMaker inference data processing | (GB processed) × $0.016/GB ([SageMaker pricing](https://aws.amazon.com/sagemaker/ai/pricing/)) | ≈ $32–$35 (base) |
| SageMaker inference duration | (total seconds) × $0.000040/sec ([SageMaker pricing](https://aws.amazon.com/sagemaker/ai/pricing/)) | $172.80 (base) |

To instantiate Flink compute, the provided notes used an example scaling based on Managed Flink scaling (e.g., up to **8 KPUs for 8,000 records/sec**) and a workload of **6,000 events/sec**, producing an estimated **~6 KPUs** average. Managed Flink also charges **one additional KPU per Apache Flink application for orchestration** ([Flink pricing](https://aws.amazon.com/managed-service-apache-flink/pricing/)). Under the base model, total KPU averaged for compute becomes **7** for the month, giving Flink compute ≈ 7 × 720 × $0.11 = **$554.40**.

**Match-time monthly subtotal (base, excluding any engineering/monitoring overhead not priced here):**  
Kinesis ($640.15) + Flink compute ($554.40) + Flink storage ($30.00) + DynamoDB ($27.00) + SageMaker ($≈205) ≈ **$1,456/month** to **$1,485/month**, depending on the exact GB processed per inference payload (the provided notes approximated this as ~$32–$35) and on whether storage should also include the orchestration KPU. The biggest uncertainty term in this worksheet is the **effective Flink KPU-hours** (operator complexity and windowing) and the **per-inference payload size and duration** (SageMaker), both of which are tunable.

#### Sensitivity knob: reducing client telemetry volume
Because Kinesis ingest/retrieval and S3 storage are modeled per-GB using the cited rates ([Kinesis pricing](https://aws.amazon.com/kinesis/data-streams/pricing/?nc1=h_ls), [S3 pricing](https://aws.amazon.com/s3/pricing/)), reducing telemetry volume roughly reduces those cost components proportionally in this model. The provided notes include a what-if where **telemetry is halved (m_r = 0.5)**, which halves Kinesis and S3 storage and (if partition pruning is aligned) Athena scan volume as well. This design should therefore include aggressive but safe telemetry sampling/batching so long as evaluation confirms the FN target.

#### (b) Offline investigation path (monthly)
Offline costs are dominated by **S3 storage + Athena scanning + investigator egress**. Using the provided investigation assumptions (**0.1% of matches investigated** => **43,200 investigations/month**, **0.5 GB scanned per investigation**):

S3 average stored telemetry is modeled as about **1,013 GB/month** from a 7-day retention and daily volume derived from the 4.34 TB/month baseline, and costs about 1,013 × $0.0265 = **$26.84** ([S3 pricing](https://aws.amazon.com/s3/pricing/)). Athena scan volume is 43,200 × 0.5 GB = 21.6 TB, and costs 21.6 × $5/TB = **$108** ([Athena pricing](https://aws.amazon.com/athena/pricing/?did=ap_card)). If investigators download ~20MB artifacts each, egress is 43,200 × 20MB ≈ 864GB, costing 864 × $0.09/GB ≈ **$77.76** ([EC2 data transfer snippet](https://aws.amazon.com/ec2/pricing/on-demand-backup/)).  

**Offline monthly subtotal (base):** **~$213/month** plus any investigator tooling costs not priced here.

### Reproducible test methodology to verify TP>98% and FN<2%

Because operational “ground truth” is noisy and delayed in real systems, FN/TP claims must be validated with **episode-level labels** and **latency-aware evaluation rules**. Prior work notes that evaluation labels can be delayed (e.g., bans issued later), producing delayed waves and complicating “what was cheating when” alignment ([AAAI paper on delayed VAC waves](https://cdn.aaai.org/ojs/14745/14745-28-18263-1-2-20201228.pdf#page=2)). Human review labels can also be unreliable early: Valve talk coverage reports Overwatch conviction probabilities of **15–30%**, while VACnet conviction is reported much higher, implying label quality variance ([PC Gamer coverage](https://store.steampowered.com/oldnews/?appgroupname=Ricochet&appids=10,80,30,40,60&feed=pcgamer&headlines=0)). Therefore, the lab must generate deterministic, auditable ground truth.

#### 1) Safe, bounded testbed design
NIST SP 800-115 provides guidance for planning and conducting security tests, including defining acceptable levels of intrusiveness and using assessment plans with explicit boundaries to prevent accidental disruption or disclosure ([NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final)). Apply this by running cheat scripts in a sealed evaluation environment with strict account isolation, rate limits, and controlled network profiles so the testbed remains safe and reproducible.

#### 2) Ground-truth cheat labeling
Use deterministic cheat scripts and a server-side match manifest as the labeling “source of truth,” assigning each player slot to a role such as clean, cheat_script_<id>, or attack_sim_<id>. Prevent contamination and leakage by splitting on trace/group boundaries before any feature fitting and ensuring preprocessing “fit” uses only training/dev data (scikit-learn warns against leakage and recommends pipeline-based separation) ([scikit-learn common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html?highlight=kfold); [scikit-learn on avoiding leakage](https://scikit-learn.org/stable/common_pitfalls.html?highlight=mean_squared_error)).  

#### 3) Logging for offline re-scoring and auditability
To make results reproducible, record both raw time-stamped events and derived feature inputs with stable identifiers. OpenTelemetry defines traces/spans and event semantics, supporting trace/span correlation and event timestamps that enable re-scoring from recorded decision inputs ([OpenTelemetry traces data model](https://opentelemetry.io/docs/specs/otel/trace/data-model/); [OpenTelemetry semantic conventions for events](https://opentelemetry.io/docs/specs/semconv/general/events/)).  

#### 4) Evaluation metrics and timing windows (what counts as TP vs FN)
For binary classification metrics, operational confusion-matrix definitions apply: recall/TPR = TP/(TP+FN) and FNR is FN/(TP+FN) at the chosen operating rule ([ROC analysis / confusion-matrix definitions](https://www2.cs.uh.edu/~acl/cs6397/Doc/2006-PRL-An%20Intro%20to%20ROC%20analysis.pdf#page=2)). Because anti-cheat detections are time-based, “detection in time” must be defined using a latency/tolerance rule over cheat episodes rather than treating each window independently. For temporal event detection, evaluation must handle delayed/neighboring effects and can use soft/temporal tolerant evaluation concepts ([SoftED](https://arxiv.org/abs/2304.00439)).  

A practical episode-based rule is: define each ground-truth cheat episode interval [start,end], and a TP occurs if the system emits an alert within an allowed tolerance window around that interval; otherwise it counts as an FN. This avoids undercounting FN caused by delayed evidence accumulation.

#### 5) Statistical confidence intervals and sample size planning
To claim **FN rate <2%**, compute a one-sided upper confidence bound on the FN proportion using exact binomial methods (Clopper–Pearson). SAS describes exact (Clopper–Pearson) confidence limits for binomial proportions ([SAS/STAT Clopper–Pearson](https://support.sas.com/documentation/cdl/en/statug/66103/HTML/default/statug_freq_details37.htm)). The provided notes also indicate that if the required evaluation passes with **zero false negatives (k_fn = 0)** and you want a **95% one-sided upper bound ≤ 0.02**, you need approximately **149 cheat encounters** (round up to 150). This provides a reproducible pass/fail criterion independent of model ranking metrics.

Use the same approach for false positives as well so regressions don’t go unnoticed, even if the stated target focuses on FN.

#### 6) CI regression and reproducibility requirements
Run automated regression matches in CI across the platform module matrix, using deterministic seeds and immutable test artifacts. Reproducibility guidance recommends freezing randomness via fixed seeds and storing raw data behind results ([10 Simple Rules for Reproducible Computational Research](https://multix.io/multix-docs/files/reproducibility.pdf#page=30)) and using CI with deterministic test suites and positive/negative controls ([SCECpedia reproducibility checklist](https://strike.scec.org/scecpedia/Software_Reproducibility)).  

Finally, version every evaluation artifact: dataset/trace version, model artifact identity, feature schema version, and threshold configuration. MLflow supports environment and dependency capture and reproducible tracking of runs ([MLflow tracking quickstart](https://mlflow.org/docs/latest/tracking/quickstart)), and MLflow also supports recording Git context for traceability ([MLflow Git version tracking](https://mlflow.github.io/mlflow-website/docs/latest/genai/version-tracking/track-application-versions-with-mlflow/)).  

---

## Conclusion

This design treats the game client as untrusted and makes the server authoritative for enforcement outcomes, while the client supplies lightweight, session-scoped evidence that the backend can audit and re-score. The detection strategy is layered—server-side feasibility validation, shot/movement window behavioral scoring, and confidence-gated graduated enforcement—because layered ensembles are the most plausible way to keep false negatives extremely low across evolving cheat strategies.  

Meeting “TP>98% and FN<2%” should be treated as an empirical requirement that must be proven with episode-based, latency-aware evaluation and exact binomial confidence bounds in a deterministic lab/CI testbed. The provided architecture and worksheet cost model give a concrete path to build, scale, and validate such a system without requiring heavy always-on client overhead.
