# Build a defensible cross-platform anti-cheat

A credible design can support **up to 1 million concurrent users** only if it treats the client as an untrusted evidence source, keeps competitive game state server-authoritative, and separates low-latency containment from slower forensic analysis. Here, **true-positive rate (TPR), recall, or sensitivity** means `TP/(TP+FN)`, while the **false-negative rate (FNR)** means `FN/(TP+FN)=1−recall`; therefore the requested **TPR above 98% and FNR below 2% are mathematically the same operating-point requirement**, not two independent guarantees ([NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf)). A **false positive** is a legitimate session incorrectly escalated, and precision is the fraction of escalated cases that are actually cheating; both must be reported separately because accuracy can look strong on imbalanced data ([Precision/Recall on Imbalanced Test Data](https://proceedings.mlr.press/v206/shang23a.html)). The architecture below can plausibly reduce cheating across PC and consoles, but no cited study establishes the requested operating point across all cheat families, platforms, and future evasions. Published experiments report **98.9% aimbot accuracy and 99.2% triggerbot accuracy** in one dataset, while another reports **97.64% accuracy** on a real CS:GO dataset; these results are not production-wide recall guarantees ([Deep Learning and Multivariate Time Series for Cheat Detection in Video Games](https://ieeexplore.ieee.org/abstract/document/9564219); [BotScreen](https://www.usenix.org/conference/usenixsecurity23/presentation/choi)). The 98%/2% target must therefore be an acceptance criterion measured on a sealed, labeled, platform-stratified benchmark rather than an architectural assumption.

## Use server authority and graded platform trust

The design should combine **server-authoritative simulation, platform-aware integrity signals, behavioral analytics, identity graph analysis, and human review**. Server authority should validate movement, acceleration, fire cadence, cooldowns, hit registration, visibility, inventory, packet sequencing, and replay protection; Steam specifically recommends dedicated servers and server-side validation because peer-to-peer hosts have excessive control ([Steam VAC and Game Bans](https://partner.steamgames.com/doc/features/anticheat)). The client may report evidence, but it must never determine authoritative state, risk decisions, or sanctions.

“Platform attestation” should mean a **nonce-bound, server-verified integrity result with graded confidence**, not a Boolean claim that a player is legitimate. Windows can provide signed runtime reports containing loaded-driver and code-integrity information when TPM 2.0, Secure Boot, VBS, HVCI, IOMMU, and related requirements are met ([Microsoft `GetRuntimeAttestationReport`](https://learn.microsoft.com/en-us/windows/win32/api/sysinfoapi/nf-sysinfoapi-getruntimeattestationreport)). Android Play Integrity provides app, installation, device, emulation, and risky-interaction verdicts, while Apple App Attest uses server challenges but does not prove that the operating system is uncompromised ([Google Play Integrity overview](https://developer.android.com/google/play/integrity/overview); [Apple: Establishing your app’s integrity](https://developer.apple.com/documentation/DeviceCheck/establishing-your-app-s-integrity)). Missing or degraded attestation should reduce confidence or restrict ranked access—not automatically prove cheating.

| Platform | Default trust and collection | Stronger optional control | Architectural limitation |
|---|---|---|---|
| Windows PC | Signed build, server telemetry, coarse security posture, nonce-bound attestation | Narrowly scoped signed driver and runtime integrity report | Privileged code increases privacy, compatibility, and attack-surface risk ([Microsoft GDK introduction](https://learn.microsoft.com/en-us/gaming/gdk/_content/gc/intro/overviews/introduction)) |
| Linux/Proton and macOS | Signed launcher/build state, server telemetry, vendor-supported token where available | Platform-specific attestation or anti-cheat module | Windows kernel-driver assumptions do not transfer; vendor support varies ([Epic Anti-Cheat Interfaces](https://dev.epicgames.com/docs/epic-online-services/trust-and-safety/anti-cheat-interfaces/anti-cheat-interfaces)) |
| Xbox and PlayStation | Platform authentication, signed game build, server telemetry, platform-approved services | Platform-specific security interfaces if certified | Do not assume arbitrary process, memory, or kernel access; console games operate in restricted environments ([Epic Anti-Cheat Interfaces](https://dev.epicgames.com/docs/epic-online-services/trust-and-safety/anti-cheat-interfaces/anti-cheat-interfaces)) |
| Android | Play Integrity verdict, app signature/version, server telemetry | Device and account risk signals | Verdicts require nonce/request binding and tiered enforcement ([Google Play Integrity overview, detailed guidance](https://developer.android.com/google/play/integrity/overview?authuser=63)) |
| iOS/iPadOS | App Attest assertion, DeviceCheck state, server telemetry | Additional platform-approved risk signals | App Attest is unavailable on every device and does not establish complete OS integrity ([Apple `isSupported`](https://developer.apple.com/documentation/devicecheck/dcappattestservice/issupported?language=objc)) |

The trust boundary is deliberate: **clients are untrusted; PC privileged adapters are more observable but still not fully trusted; platform services attest platform state; game servers own game state; backend services own evidence aggregation and sanctions**. Kernel anti-cheat can improve visibility into processes, memory, drivers, and system state, but research finds that privileged systems still do not eliminate cheating and create privacy concerns ([Anti-Cheat: Attacks and the Effectiveness of Client-Side Defences](https://tomchothia.gitlab.io/Papers/AntiCheat2024.pdf); [You Shall Not Pass into Ring-0](https://www.microsoft.com/en-us/research/publication/you-shall-not-pass-into-ring-0-a-user-privacy-friendly-anti-cheat-architecture-for-personal-computers/)).

```text
 PC / Console Clients
 ┌──────────────────────────────────────────────────────────────┐
 │ Signed game build                                            │
 │ Compact client telemetry and local ring buffer                │
 │ Optional PC integrity/attestation adapter                    │
 │ No client authority over state, risk, or sanctions            │
 └──────────────────────────┬───────────────────────────────────┘
                            │ authenticated session, nonce, schema
                            ▼
                 Regional edge/session gateway
          DDoS protection · rate limits · identity checks
                            │
                            ▼
                 Authoritative game-server fleet
          movement · weapons · hits · visibility · sequencing
                    │                         │
       low-latency policy/cache               │ durable evidence
                    ▼                         ▼
          Admission/risk cache          Regional durable stream
       ranked restriction/quarantine      partitioned by match/region
                                              │
                          ┌───────────────────┴───────────────────┐
                          ▼                                       ▼
                 Online feature processing                 Object storage
             aim · timing · movement · integrity       replay · training · audit
                          │                                       │
                 Rules + model inference                 Batch/graph analysis
                          └───────────────────┬───────────────────┘
                                              ▼
                               Decision/enforcement service
                           observe · restrict · suspend · ban
                                  │          │          │
                                  ▼          ▼          ▼
                           Matchmaking   Appeals   Human review
                                              │
                                   Versioned model/rule pipeline

 Cross-cutting: encryption, pseudonymous IDs, access control,
 retention/deletion, regionalization, immutable audit logs, rollback.
```

## Detect with compact evidence and delayed corroboration

The collection-to-enforcement pipeline should proceed from authoritative events to normalized features, deterministic rules, probabilistic scoring, review, and reversible enforcement:

**Collection and normalization.** The server records tick-aligned accepted inputs, positions, visibility and occlusion, weapon state, shots, hits, damage, movement transitions, packet sequence, network quality, party relationships, and platform-integrity results. The client adds compact integrity and input metadata, not raw memory, screenshots, full keystrokes, or unrelated process contents. Normalize to server ticks and condition behavior on weapon, map, field of view, input device, frame rate, latency, movement state, rank, and target visibility.

**Feature extraction.** Build event windows around target exposure, firing, hits, kills, deaths, and movement transitions, plus rolling per-match and multi-match features. Useful aim features include target-relative yaw and pitch, angular velocity and acceleration, exposure-to-alignment time, overshoot and correction, visibility-conditioned hit probability, target-switch timing, reaction-time distributions, and recoil compensation ([Detecting Passive Cheats in Online Games via Performance-Skillfulness Inconsistency](https://ieeexplore.ieee.org/abstract/document/8023159)). Raw accuracy, headshot rate, or reaction time must not independently trigger bans because highly skilled players can resemble aimbot users ([BotScreen paper PDF](https://www.usenix.org/system/files/usenixsecurity23-choi.pdf)).

**Rules and models.** Deterministic rules handle impossible movement, fire cadence, packet sequence, signed-build failures, invalid visibility, malformed commands, and impossible state transitions. Calibrated tree or logistic models score interpretable tabular features; compact sequence models analyze aim and input windows; graph models analyze boosting, collusion, account sharing, and coordinated behavior. An evidence aggregator should require either one unequivocal invariant or multiple independent medium-confidence signals sustained across matches. Adaptive aimbots can mimic human behavior, and GAN-assisted cheats can evade known detectors, so fixed snap-angle thresholds cannot be sole ban criteria ([Aim Low, Shoot High](https://intellisec.de/research/aimbots/2020a-eurosec.pdf); [GAN-Aimbots](https://ieeexplore.ieee.org/abstract/document/9774028/)).

**Review and enforcement.** Low-risk cases remain under observation; medium-risk cases receive increased sampling, quarantine matchmaking, or ranked restriction; high-risk cases enter delayed review; confirmed cheats or hard invariants can produce suspension or bans. The review bundle should include replay windows, server events, integrity state, peer context, model and rule versions, and evidence hashes. Appeals must rerun the archived decision with the original model and threshold, preserve the original audit record, and allow reversal when evidence is insufficient. Human review is a safeguard against high-skill overlap, accessibility tools, legitimate overlays, network anomalies, and platform-specific missing signals.

**Safeguards against evasion and false positives.** Use randomized attestation checkpoints bound to session nonces, adaptive sampling after suspicious events, short encrypted pre-trigger buffers, model shadow deployment, drift monitoring, and adversarial test suites. Client-side preprocessing can lower backend load, but ordinary client state can be manipulated; client-computed conclusions must never be trusted ([BotScreen](https://www.usenix.org/conference/usenixsecurity23/presentation/choi)). If an attestation service or client agent fails, mark integrity unknown and rely on server evidence rather than automatically banning. Every model, feature transform, threshold, client module, schema, and policy needs an independent rollback version.

A lightweight telemetry tier should use asynchronous work, compact binary batches, quantized aim deltas, event-triggered high-resolution capture, and no render-thread disk or network operations. Proposed engineering budgets—not published guarantees—are **under 1–2% average CPU**, **16–32 MB resident memory**, **under 1 ms p95 added frame time**, **0.5–2 KB/s average telemetry**, and **under 1 MB compressed telemetry-module footprint**; these must be measured across representative hardware. Continuous visual inspection is unsuitable as a default: one cited visual detector required approximately **7 ms CPU inference time** in its scenario, illustrating why server events are cheaper than frame-buffer analysis ([Invisibility Cloak PDF](https://www.usenix.org/system/files/usenixsecurity24-sun-chenxin.pdf)).

## Scale regionally and fail safely

Capacity must be parameterized rather than asserted. The following test envelope uses **100,000, 500,000, and 1,000,000 concurrent users**, **10 players per match**, **20-minute sessions**, **0.5, 1, and 2 events per player-second**, **100, 150, and 250-byte serialized events**, and **2×, 3×, and 5× peak-to-average multipliers** ([Amazon Kinesis Data Streams pricing](https://aws.amazon.com/kinesis/data-streams/pricing/)).

| Case | Average events/s | Peak events/s | Uncompressed daily volume at stated event size |
|---|---:|---:|---:|
| Low: 100k users, 0.5 events/s, 100 B | 50,000 | 100,000 | 432 GB/day |
| Central: 500k users, 1 event/s, 150 B | 500,000 | 1,500,000 | 6.48 TB/day |
| High: 1m users, 2 events/s, 250 B | 2,000,000 | 10,000,000 | 43.2 TB/day |

These are scenario outputs, not vendor capacity guarantees. Match starts per second are calculated as `users/(players per match × session seconds)`; at **1 million users, 10 players, and 1,200 seconds**, the result is **83.3 match starts per second**, while the dominant sizing variable remains event rate multiplied by payload size. A **10-second inference cadence** at 1 million users creates **100,000 feature requests per second**, whereas a **60-second cadence** creates approximately **16,667 requests per second**; batched windows are therefore preferable to per-event inference ([Google Cloud gaming analytics architecture](https://storage.googleapis.com/cloud-training/T-GCPPDE-A/v1.2.x/On-demand/OD_02_PDE_Designing_Data_Processing_Systems.pdf)).

Use local game-server collection, regional authenticated gateways, durable partitioned streams, parallel feature processing, object storage for cold data, and independently scalable inference and review. Partition primarily by match for ordering and reconstruction, then maintain compact player-keyed materialized state for longitudinal and graph features. GameLift describes local game-server collection and export to monitoring backends, while Google’s gaming architecture uses asynchronous messaging, parallel processing, analytics, and object storage ([Amazon GameLift telemetry architecture](https://docs.aws.amazon.com/gameliftservers/latest/developerguide/gamelift-servers-metrics-architecture.html); [Google Cloud gaming analytics architecture](https://storage.googleapis.com/cloud-training/T-GCPPDE-A/v1.2.x/On-demand/OD_02_PDE_Designing_Data_Processing_Systems.pdf)).

The game path must not synchronously depend on anti-cheat cloud services. Bounded queues should preserve integrity failures and impossible-state evidence first, aggregate ordinary telemetry next, and drop redundant diagnostics first; AWS recommends queues that smooth load without allowing unbounded backlog ([AWS Well-Architected: Fail fast and limit queues](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel05-bp04.html)). Gameplay continues under server validation when telemetry, enrichment, or model inference fails. A regional warm standby can target recovery in minutes with some data loss, while active-active can approach near-zero recovery point and recovery time at materially greater synchronization and conflict-management cost ([AWS Well-Architected disaster recovery strategies](https://docs.aws.amazon.com/wellarchitected/2022-03-31/framework/rel_planning_for_recovery_disaster_recovery.html)).

Recommended operational objectives are proposed targets: **online feature freshness under 5 seconds**, **regional telemetry acknowledgement p99 under 250 ms**, **online detection RPO of 30–60 seconds**, **forensic RPO under 5 minutes**, and **regional failover RTO of 5–15 minutes**. The benchmark must also test reconnect storms, hot partitions, model outages, stream lag, regional loss, replay storms, bounded load shedding, and recovery beyond rated capacity; Google recommends evaluating throughput, concurrency, p99 latency, errors, resource utilization, and overload behavior ([Google Cloud Load-Testing Guidance](https://docs.cloud.google.com/load-balancing/docs/backend-service-load-testing); [Google SRE Service Best Practices](https://sre.google/sre-book/service-best-practices/)).

## Model July 2025 costs transparently

The following is a planning estimate, not a provider quote. It uses the July 2025-relevant **Kinesis Standard On-Demand** inputs of **$0.08/GB written**, **$0.04 per stream-hour**, separate retrieval charges, and **1-KB record rounding**; Kinesis On-Demand Advantage was announced in November 2025 and must not be used as a July 2025 price ([Kinesis On-Demand Advantage announcement](https://aws.amazon.com/about-aws/whats-new/2025/11/amazon-kinesis-data-streams-ondemand-advantage/); [Kinesis Data Streams pricing](https://aws.amazon.com/kinesis/data-streams/pricing/)). Some older examples quote **$0.032/GB ingestion and $0.016/GB retrieval**; those are a different pricing example or interpretation and are not used for the July 2025 Standard estimate.

Assumptions are **30 days per month**, **three months of raw retention**, **10% telemetry export/egress**, **10/50/200 TB per month of CDN distribution**, and scenario staffing of **6/15/30 FTEs**. CDN planning uses **$0.085/GB for the first 10 TB/month in the United States**, while CloudWatch log ingestion uses **$0.50/GB** ([AWS CloudFront cost analysis](https://aws.amazon.com/blogs/networking-and-content-delivery/implementing-granular-cost-analysis-for-multi-tenant-cloudfront-distributions/); [Amazon CloudWatch pricing](https://aws.amazon.com/cloudwatch/pricing/)). The totals below retain the supplied planning model’s broader assumptions for edge checks, stream processing, inference, databases, monitoring, backup, security, and disaster recovery; high-volume ingestion is explicitly an extrapolation.

| Monthly cost category | Low | Central | Peak |
|---|---:|---:|---:|
| Client CDN: 10/50/200 TB | $850 | $4,250 | $17,000 ([AWS CloudFront cost analysis](https://aws.amazon.com/blogs/networking-and-content-delivery/implementing-granular-cost-analysis-for-multi-tenant-cloudfront-distributions/)) |
| Game-server and edge checks | $20,000 | $100,000 | $400,000 (planning assumption) |
| Telemetry ingestion | $716 | $21,500 | $286,000* (planning model using [Amazon Data Firehose pricing](https://aws.amazon.com/firehose/pricing/)) |
| Stream processing | $5,000 | $30,000 | $150,000 (planning assumption) |
| Model inference | $5,000 | $25,000 | $100,000 (planning assumption) |
| Operational database/indexes | $10,000 | $40,000 | $150,000 (planning assumption) |
| Object storage | $569 | $50,000 | $665,000 (three-month raw-retention assumption; [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/)) |
| Telemetry export/egress | $210 | $6,300 | $84,000 (10% export assumption; [AWS CloudFront cost analysis](https://aws.amazon.com/blogs/networking-and-content-delivery/implementing-granular-cost-analysis-for-multi-tenant-cloudfront-distributions/)) |
| Logs | $124 | $3,700 | $49,000 ([Amazon CloudWatch pricing](https://aws.amazon.com/cloudwatch/pricing/)) |
| Monitoring/alerting | $5,000 | $20,000 | $80,000 (planning assumption) |
| Backup/disaster recovery | $5,000 | $25,000 | $300,000 (planning assumption) |
| Security/key management | $3,000 | $10,000 | $30,000 (planning assumption) |
| CI/CD/test infrastructure | $1,000 | $5,000 | $20,000 (planning assumption) |
| **Infrastructure subtotal** | **$56,500** | **$340,750** | **$2,331,000** (planning model) |
| Loaded operations staffing | $99,750 | $249,375 | $498,750 (6/15/30 FTE assumption; [BLS software-developer wage data](https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm)) |
| **Recurring monthly total** | **$156,250** | **$590,125** | **$2,829,750** (planning model) |
| **Recurring annual total** | **$1.88M** | **$7.08M** | **$33.96M** (monthly total × 12) |

\*The peak ingestion line exceeds the cited first-tier Firehose range and is a placeholder, not a quote ([Amazon Data Firehose pricing](https://aws.amazon.com/firehose/pricing/)). The labor line uses a loaded **$199,500 per FTE-year** assumption derived from the **$133,080 May 2024 median software-developer wage** and a 1.5 multiplier; BLS wage data are not fully loaded employer costs ([BLS Software Developers, QA Analysts, and Testers](https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm)).

One-time engineering should be separated from recurring cloud spend. A reasonable planning range is **$3.5 million low, $10.9 million central, and $22.0 million peak/multi-platform**, covering client/server engineering, data platform and models, privileged-code compatibility, security and privacy review, QA labs, trust-and-safety tooling, certification preparation, and contingency; these are estimates, not published prices. Xbox optional certification is paid but does not publish a universal fee, while Steam Direct lists **$100 per product** ([Microsoft optional certification submissions](https://learn.microsoft.com/en-us/gaming/game-publishing/concepts/certification/certification-optional-submissions); [Steam Direct fee](https://partner.steamgames.com/doc/gettingstarted/appfee)).

Costs scale approximately linearly with event rate, payload size, retention, replication, and full-stream consumers. Reducing a **1,024-byte central payload to 256 bytes** reduces modeled raw volume from approximately **724 TiB to 181 TiB per month** and modeled direct ingestion from approximately **$21,500 to $5,400 per month** ([Amazon Data Firehose pricing](https://aws.amazon.com/firehose/pricing/)). Increasing raw retention from **three to twelve months** approximately quadruples retained raw storage, while an additional full regional copy adds roughly another storage and transfer path ([Amazon S3 pricing](https://aws.amazon.com/s3/pricing/)). The primary cost controls are server-side aggregation, compact binary encoding, adaptive sampling, short hot retention, compressed object storage, selective replication, and expensive inference only for suspicious sessions.

## Validate labels, detection, and million-user behavior

The benchmark must establish labels before measuring the 98% target. Controlled positives should include internally authorized aim assistance, ESP/wall-information exposure, triggerbots, recoil and timing automation, memory/code tampering, input macros, packet manipulation, external or second-device assistance, account sharing, boosting, and collusion. Each record should include cheat family, version, activation time, privilege level, platform, and observable capability. Controlled executions provide the strongest labels; replayed traces, synthetic transformations, and live-investigation cases should be reported separately because they do not provide identical causal evidence ([Detecting Passive Cheats in Online Games](https://www.eecis.udel.edu/~dpliu/papers/dsn17.pdf); [Robust Vision-Based Cheat Detection in Competitive Gaming](https://about.roblox.com/publications/robust-vision-based-cheat-detection-in-competitive-gaming)).

The legitimate set must deliberately include ordinary and elite players, controllers, mouse and keyboard, accessibility devices, overlays, capture software, antivirus products, variable frame rates, high latency, packet loss, supported virtual machines, low-end hardware, and every supported platform. High-skill legitimate players are a documented false-positive risk, so they must not be removed as outliers ([Detecting Passive Cheats in Online Games](https://www.eecis.udel.edu/~dpliu/papers/dsn17.pdf)). Human reviewers should be blinded to detector output, review fixed evidence bundles independently, record confidence, and send disagreements to adjudication. Unresolved cases must remain unknown rather than being silently labeled legitimate; imperfect reference standards should be reported as agreement rather than definitive diagnostic accuracy ([FDA Statistical Guidance on Diagnostic Tests](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda)).

Use grouped, temporal, platform-stratified splits: **60% development, 20% validation, and 20% sealed final test** by player, account, device, household where relevant, and near-duplicate trace; hold out entire cheat families, implementations, versions, and vendors for final evaluation. Add rolling temporal tests across patches and a secret red-team set. Freeze features, thresholds, model weights, exclusions, and analysis code before opening the final test. Report session-level and player-level recall, FNR, FPR, precision at several realistic prevalence values, calibration, coverage, and detection latency, with two-sided 95% Wilson or exact intervals and clustered bootstrap or hierarchical treatment for repeated players ([FDA Statistical Guidance on Diagnostic Tests](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda); [NIST Engineering Statistics Handbook](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm)).

The reproducible execution sequence is:

1. Freeze and hash client, server, agent, feature, model, policy, and threshold versions.
2. Register every session, player, device, cheat, label, split, and evidence artifact with immutable IDs.
3. Run offline controlled, legitimate, replayed, human-reviewed, held-out, and adversarial datasets.
4. Test server invariants with invalid movement, fire rates, timestamps, packet duplication, reordering, replay, and desynchronization.
5. Run red-team tests against memory, kernel, DMA, overlays, computer vision, input adapters, macros, account sharing, collusion, and humanized behavior.
6. Load-test **1 million concurrent users**, then **2× and 3× admission bursts**, hot regions, 5-, 15-, and 60-minute processing backlogs, reconnect storms, dependency failures, regional loss, replay storms, and overload beyond rated capacity.
7. Measure throughput, connection rate, p50/p95/p99 latency, errors, queue depth, dropped telemetry, CPU, memory, network, inference saturation, recovery time, and cost per million session-hours ([Google Cloud Load-Testing Guidance](https://docs.cloud.google.com/load-balancing/docs/backend-service-load-testing)).
8. Compare baseline and enabled clients using randomized matched runs; record CPU, memory, frame-time percentiles, low-frame-rate impact, startup, binary and patch size, bandwidth, battery, thermals, crashes, hangs, and input latency ([ISO/IEC 25010 performance-efficiency model](https://iso.isodoc.my/iso/ISO%20IEC%2025010-2023%20PDF.pdf)).
9. Run privacy minimization, access-control, deletion, encryption, pseudonymization, and re-identification tests under a documented data-flow map ([NIST Privacy Framework 1.1](https://www.nist.gov/privacy-framework/privacy-framework-11-privacy-risk-management-practices)).
10. Deploy in shadow mode, then warnings, quarantine, temporary restrictions, corroborated suspensions, and finally permanent bans; preserve appeals and rollback at every stage.

A pass requires the **point estimate of recall at least 98% and FNR no more than 2%**, with confidence bounds meeting the preregistered requirement for the primary threat set and each material platform/cheat-family stratum. No numerical false-positive target was supplied, so it must be set separately before testing; otherwise the system could technically meet recall by punishing legitimate players. If a target fails, do not retune on the sealed test: freeze the result, expand development data, add missing cheat or legitimate strata, retrain, and repeat validation with a new sealed test. Required artifacts include dataset manifests, label provenance, split files, hashes, model weights, feature schemas, seeds, infrastructure-as-code, load profiles, raw results, confidence intervals, resource traces, reviewer agreement, privacy audits, red-team reports, and signed rollout decisions ([ISO/IEC/IEEE 29119-3:2021](https://www.iso.org/standard/79429.html)).

## Conclusion

The strongest feasible design is a **portable server-authoritative core with platform-specific integrity adapters**, compact evidence collection, regional streaming, object-storage replay, and delayed multi-signal enforcement. It should reserve privileged PC controls for high-integrity queues, use platform services rather than unsupported kernel assumptions on consoles, and degrade toward delayed detection—not mass false bans—when telemetry or attestation fails.

The requested 98% recall and under-2% FNR are measurable goals for a documented threat population, not claims that architecture alone can support. Success depends on representative controlled cheats, difficult legitimate-player negatives, held-out adaptive attacks, grouped temporal evaluation, confidence intervals, client-overhead gates, and a cost policy that aggregates telemetry before it reaches expensive streams, logs, storage, or inference services.
