![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-green.svg)
![Platform: Red%20Hat%20OpenShift-red.svg](https://img.shields.io/badge/Platform-Red%20Hat%20OpenShift-red.svg)
![AI: Private%20AI-blue.svg](https://img.shields.io/badge/AI-Private%20AI-blue.svg)
![Architecture: Public%20Reference-orange.svg](https://img.shields.io/badge/Architecture-Public%20Reference-orange.svg)

# TryNessa AI Reference Architecture

Private family-focused AI platform patterns using Red Hat OpenShift, OpenShift AI, OpenShift Virtualization, Ansible Automation Platform, Event-Driven Ansible, AMD Strix Halo, Apple Silicon, Hugging Face model research, and disciplined staging-to-production validation.

This repository shares the architecture patterns, validation discipline, and platform lessons behind TryNessa AI. It does not publish the TryNessa.com product source code or private implementation details.

> **Current product boundary (September 12, 2026):** TryNessa offers useful free Chat and Learning with finite usage, plus monthly Family, Pro and Family Pro capacity plans. Linked Devices remain user-controlled. Owner labs and historical architecture examples do not become public features through a subscription. See [Current Product Boundary](./docs/CURRENT_PRODUCT_BOUNDARY.md) and [bounded plans and billing reliability](./docs/66-bounded-plans-and-billing-reliability.md).

TryNessa AI is a private family-focused AI platform built around a simple principle: AI should help people learn, protect private work, and use user-controlled compute where possible.

> "Our goal is to help people do great things and improve humanity through AI."
>
> Matt Faust, 2026-05-03

## Try the family tools

[Which answer would you send home?](docs/85-two-answers-to-one-notice.md) Compare two reminders after a meeting moves. A correct subtraction can still leave a family at the wrong door.

[Get ready for telescope night in one hour](docs/84-get-ready-for-telescope-night.md). Turn a fictional school note into a checklist, see how a ten-minute delay changes the evening, and rehearse two questions about the exhibit.

## Evaluating private models — December 12, 2026

[Check a model before changing a shared assistant](docs/78-private-model-evaluation.md). A fictional science club counts the files it still needs, tests a faster model against ten charts and catches a mistake that would have misled a student.

[Test who can use an experimental model](docs/80-assistant-modes-and-permissions.md). The club prepares a telescope night notice. [Pause the writer after word five](docs/80-assistant-modes-and-permissions.md#watch-a-private-rehearsal) to check whether a preview is live and who can reopen the finished conversation.

[Keep unfinished images and clips private](docs/81-reviewing-posters-and-flipbooks.md). A tabletop exercise turns a three-card flipbook into a test for late results, missing review decisions and private pickup.

[Can the announcer stop in time?](docs/82-interrupting-an-announcement.md) Rain moves telescope night indoors. An offline exercise checks whether a delayed voice reply can still send people outside.

[Which jobs fit on two computers?](docs/83-two-club-computers.md) The club has 16 GiB to spare, yet a 13 GiB sky map won’t fit. Try two smaller jobs and see what happens to a private rehearsal when the booth goes offline.

## Deployment readiness and upstream options — November 25, 2026

Use a twelve-area worksheet and a fictional library example to estimate readiness and prioritize validation. The companion guide compares OKD, AWX and other community projects by the work it takes to operate them. [Readiness scoring method](docs/70-deployment-readiness.md) · [Upstream platform options](docs/71-upstream-platform-options.md)

## Latest conversion release — November 12, 2026

[Mobile checkout and a useful first task](docs/69-mobile-checkout-and-first-use.md)
records the four-product onboarding improvements, actual sandbox purchase and
cancellation proof, responsive testing and its limits. Existing cards and accounts
are preserved. Sandbox tests are not customer revenue or proof of profitability.

## Product direction — November 12, 2026

[Four focused AI workflows](docs/68-outcome-focused-ai-products.md) explains the
customer jobs, preservation boundaries and business hypotheses behind the new
PRIORITYmicro operations desk, XpressContact enquiry capture, AiZipZap follow-up
desk and TryNessa guided tasks. The direction is being tested against real use
and purchases; it is not a profitability claim.

## Engineering update — October 6, 2026

[Verified inference and operations lessons](docs/67-verified-inference-and-operations-lessons.md)
covers M5 Max MTP qualification, worker retirement and availability, truthful
knowledge freshness and web sources, image safeguards, predictable scheduled
messages, and storage/backup validation. The summary distinguishes historical
proof from current health and recovered service from permanent hardware repair.

## Why This Repo Is Different

This is not a slide-deck architecture sketch. It is a public-safe record of a real private AI platform that has been built, broken, benchmarked, repaired, and hardened over many production runs.

The architecture combines:

- a compact bare-metal OpenShift platform for the application, data, storage, automation, and release discipline
- a Strix Halo / AMD Ryzen AI Max+ 395 system with 128 GB unified memory as a real OpenShift AI worker node
- a MacBook Pro M5 Max with 128 GB unified memory as a private Apple Silicon Linked Device for OCR, AI Vision, image workflows, and high-memory model experiments
- a high-throughput Thunderbolt 5 / USB4 direct sideband between the Apple Silicon and OpenShift AI-worker lane
- a model lab that continuously evaluates Hugging Face candidates, GGUF builds, MLX builds, Ollama paths, `llama.cpp` paths, and OpenShift AI / KServe-style serving patterns

The goal is to show how a small team can build serious private AI infrastructure without pretending everything requires a rack-scale DGX appliance on day one.

## What This Repo Is

Public reference architecture for TryNessa AI / TryNessa.com.

It documents:

- platform patterns that worked in a real OpenShift environment
- Red Hat product integration across OpenShift, OpenShift AI, OpenShift Virtualization, AAP, EDA, and ODF/Ceph
- private-AI inference lane design across cluster GPU, CPU fallback, Apple Silicon Linked Devices, and BYO-AI concepts
- validation discipline, staging-before-production release habits, browser proof expectations, and exact-digest promotion mindset
- public-safe family AI, Learning, OCR/vision, Linked Devices, and archived NessaClaw boundary patterns
- archived Smart Home patterns using Home Assistant as the open-source hub where practical
- mobile UX and generated-artifact continuity patterns for private AI products
- sanitized lessons from running a private AI product on real hardware

## A school maker night, from prep to follow-up

[Rehearse a paper-bridge activity, compare two supply quotes and share the organizer’s contact card](./docs/77-school-maker-night.md). The worked example includes a classroom prompt and six-month totals you can check by hand.

## A focused workflow from the product portfolio

AiZipZap lets customers commission a website, compare recurring vendor quotes, numerically investigate a polynomial or run a repeatable queue experiment. Each brief below includes inputs and a way to check the delivered files. [Inspect a run and reproduce a simulation](./docs/76-reading-an-agent-run.md) · [Worked quote comparison](./docs/75-comparing-two-quotes.md) · [Three more project briefs](./docs/74-commission-a-website-or-computation.md) · [Plan a project](https://aizipzap.com/?utm_source=github&utm_medium=referral&utm_campaign=outcome_projects)

## Public Access Posture

For a practical coding example, see [From generated code to a verified automation](./docs/65-generated-code-to-verified-automation.md). It follows a real TryNessa draft through error feedback, review and independently checked Ansible execution, with an actual-screen video and downloadable examples.

TryNessa.com provides free Chat and Learning with finite allowances and optional monthly capacity plans, as described in the dated [current product boundary](docs/CURRENT_PRODUCT_BOUNDARY.md). The [live plan page](https://www.trynessa.com/pricing) defines current offers and limits. Scoped trusted-device sharing, where manually granted, is a separate permission; a subscription does not grant shell, filesystem or private-network access.

The public reference architecture documents patterns and lessons. It is not a checkout funnel, billing implementation, or entitlement recipe.

## What This Repo Is Not

This is not the TryNessa.com product source code.

It intentionally does not publish:

- Secure Connector internals, pairing flows, protocols, tunnel mechanics, job schemas, or token handling
- tenant logic, production account flows, billing logic, user records, or private analytics
- private routing heuristics, premium model-selection rules, prompt chains, or product-specific safety bypass details
- Learning / Homework Buddy lesson-flow logic, worksheet parsers, anti-cheat behavior, or proprietary tutor-state mechanics
- live OpenShift topology, real route names, hostnames, IP addresses, credentials, database rows, configmaps, secrets, or private screenshots
- full NessaClaw execution recipes, tenant manifests, gateway tokens, raw OpenClaw access, or high-risk tool enablement steps

Public docs explain what was built, why it was built, what was validated, and what tradeoffs were learned. They do not expose the exact private recipe, connector internals, user data, routing heuristics, secrets, credentials, private network details, or proprietary Learning/Homework Buddy flows.

## Current Architecture Snapshot

```mermaid
flowchart LR
  User["User"] --> Public["TryNessa.com"]
  Public --> Control["Nessa control plane"]
  Control --> Safety["Routing, safety, policy, entitlement"]
  Safety --> OCP["Red Hat OpenShift"]
  Safety --> RHOAI["OpenShift AI / KServe"]
  Safety --> AAP["AAP / EDA automation"]
  Safety --> Linked["Linked Devices"]
  Safety --> BYO["User-approved BYO-AI"]
  OCP --> Response["Private response"]
  RHOAI --> Response
  AAP --> Response
  Linked --> Response
  BYO --> Response
  Response --> User
```

The production product has evolved beyond the original CPU-first cluster. Current public-safe architecture themes include:

- OpenShift as the application, data, and operations platform
- OpenShift AI and KServe as model-serving and validation building blocks
- a dedicated Strix Halo / Ryzen AI Max+ 395 lane for local accelerated inference experiments and OpenShift-hosted serving
- Apple Silicon Linked Devices, including M3 Max as an earlier reference and M5 Max with 128 GB unified memory as the current high-memory private compute lane
- GPT-OSS 120B class experimentation on Apple Silicon with fail-closed route truth
- OCR and AI Vision emphasis on private Apple Silicon and vision-language model testing
- an archived Smart Home reference pattern, with Home Assistant used where it helped connect real devices and a one-glance `House right now` answer before detailed cards
- Hugging Face model research with validation before promotion
- fail-closed privacy posture when a requested private route is unavailable
- an archived NessaClaw/OpenClaw-compatible workspace pattern, retained for possible owner-only requalification rather than advertised as a current user surface
- family-safe Learning and Homework Buddy principles, including study-companion workflow patterns, without exposing lesson-flow implementation

Recent public-safe validation note, 2026-05-13: Nessa's private release process expanded into staging-only write-path, document, family-control, linked-device, security, mobile, Learning/Homework Buddy, study-companion, tutor intent anchoring, workflow-specific Learning quality canaries, owner-first UX gates, Learning continuation-link truth, attachment-context truth, model-governance, access/support/referral, response-quality, release-truth, canary, owner-notification, weather-alert truth, maintenance-mode protocol, and release-runbook truth-sync proof suites. The public lesson is simple: a private AI product needs proof for what users can save, delete, invite, upload, select, learn, resume, archive, regenerate, support, refer, administrate, read legally, receive in production, see during maintenance, recover from stale links, and attach to current files, not only proof that a model can answer. Public docs intentionally omit private routes, account data, connector internals, prompt chains, lesson-flow internals, billing internals, exact routing heuristics, private notification routes, private locations, and production test artifacts.

Archived public demo and marketing note, 2026-05-14: this historical package described Homework Help, Document Safety and Redaction, Private Compute, Family Controls, and Nessa Now. It is preserved as an archive and must not be reused as current product advertising without requalification. See [docs/38-public-demo-and-marketing-pack.md](./docs/38-public-demo-and-marketing-pack.md).

Linked-device MTP note, 2026-05-25: the public pattern now treats MTP as a private owner/advanced preview lane, not a default Fast or Auto replacement. The Strix Halo lab showed why fair MTP comparison requires the same model family, practical quant class, current runtime, identical flags, and actual GPU backend/offload proof. A direct or gateway MTP win is not enough by itself; the full app route still has to prove first-token behavior, route isolation, fallback truth, stream finalization, browser UX, and account-policy gating before promotion. See [docs/41-owner-only-linked-device-mtp-preview.md](./docs/41-owner-only-linked-device-mtp-preview.md), [docs/11-benchmark-results.md](./docs/11-benchmark-results.md), [docs/04-linked-devices-public-pattern.md](./docs/04-linked-devices-public-pattern.md), and [docs/03-inference-lanes.md](./docs/03-inference-lanes.md).

Private Answer Engine note, 2026-05-23: the public pattern is friendly modes over governed internal routes. Basic users should see stable product modes, while owner/admin diagnostics can record sanitized route truth, fallback truth, stream finish state, latency, continuation state, and privacy class without exposing model filenames, private route IDs, routing heuristics, hardware addresses, or cluster details. See [docs/42-private-answer-engine-governed-routes.md](./docs/42-private-answer-engine-governed-routes.md).

Authenticated thread URL note, 2026-05-24: the public pattern is per-chat continuity without public sharing. A private assistant can give each persisted chat an opaque, non-sequential URL for authenticated history, reload, support, and QA proof while keeping empty new chat clean, preserving incognito policy, denying unauthorized access without existence leaks, and hiding raw database ids, account ids, model details, routes, hardware details, private paths, and debug internals from Basic users. See [docs/43-authenticated-chat-thread-urls.md](./docs/43-authenticated-chat-thread-urls.md).

Learning mission-control and native MTP rollout note, 2026-05-28: the public pattern is to make Learning surfaces expose real worksheet problem state only after extraction has proved it, and to roll native MTP into a high-deliberation owner/admin lane before making it an Auto default. Mission controls should open real study sessions and send real teach-first actions, not fake cards. Native MTP should keep full app route proof, fallback truth, persisted final-message proof, and idle-resource telemetry ahead of broad routing changes. See [docs/45-learning-mission-control-and-native-mtp-rollout.md](./docs/45-learning-mission-control-and-native-mtp-rollout.md).

Worksheet-first tutor session note, 2026-05-28: the public UX pattern is to make the worksheet the primary visible surface, move problem picking into the tutor pane, reduce direct tutor actions to a small teach-first set, and prove fit-to-page with browser geometry instead of button state alone. See [docs/46-worksheet-first-tutor-session-layout.md](./docs/46-worksheet-first-tutor-session-layout.md).

Writing follow-up truth note, 2026-05-29: one-click actions such as `Expand this` need their own product contract. They should preserve the selected lane, validate that the revised draft is materially better, avoid late no-op preservation, and render the revised result rather than a bulky before/after comparison by default. See [docs/47-writing-followup-truth-and-result-ui.md](./docs/47-writing-followup-truth-and-result-ui.md).

Red Hat platform deep-dive note, 2026-06-04: the public reference now includes a deeper explanation of how OpenShift, OpenShift AI, AAP, EDA, OpenShift Virtualization, ODF/Ceph, and MTP lanes divide responsibility in a private AI platform. The pattern is OpenShift as the application and operations foundation, OpenShift AI as the governed serving/evaluation plane, AAP as repeatable scheduled automation, EDA as bounded event-to-runbook automation, and MTP as a proof-gated preview/high-deliberation lane rather than an automatic default. See [docs/48-red-hat-platform-deep-dive.md](./docs/48-red-hat-platform-deep-dive.md).

Automation operating-model note, 2026-06-05: the public reference now calls out a practical AAP/EDA boundary that matters in real operations. Routine sweeps and maintenance belong in scheduled AAP Controller jobs that tolerate intentionally parked non-production environments. Explicit events belong in clearly named EDA watchers that launch bounded AAP triage templates and have clean webhook Service/Route ownership. See the scheduled sweep and EDA watcher sections in [docs/48-red-hat-platform-deep-dive.md](./docs/48-red-hat-platform-deep-dive.md) and [examples/aap/README.md](./examples/aap/README.md).

Response-quality golden pack note, 2026-06-17: private AI releases need a small, replayable answer-quality pack that covers homework, writing, creative, code, factual, follow-up, and attachment-adjacent tasks before promotion. The public pattern is to measure the production baseline, fix concrete failure classes, run the pack in staging on the exact candidate, promote only that artifact, and rerun the pack in production after promotion. See [docs/49-response-quality-golden-pack.md](./docs/49-response-quality-golden-pack.md).

Private chat archive storage note, 2026-06-17: persisted private AI conversations need an explicit archive lifecycle, not a hidden pile of undeletable or physically deleted rows. The public pattern is to separate active, archived, and deleted states; default history views should show active work only; archived items should remain restorable; deletion should be reversible enough for user safety and hard-delete should be reserved for explicit retention/cleanup flows. See [docs/50-private-chat-archive-storage.md](./docs/50-private-chat-archive-storage.md).

Private AI security hardening note, 2026-06-19: the public pattern treats browser-origin checks, bearer-token internal automation, prompt/tool injection, linked-device replay resistance, Smart Home discovery limits, and public-doc redaction as one product-security system. The lesson is to make AI-jacking and token misuse part of normal release proof, not only prompt copy. See [docs/51-private-ai-security-hardening-pattern.md](./docs/51-private-ai-security-hardening-pattern.md).

Security release-gate note, 2026-06-19: the public pattern turns prompt/tool injection, cross-account identifier fuzzing, connector replay resistance, and Smart Home scan limits into blocking release evidence. The gate is useful only when it is tied to the exact staged candidate and the run record states which broader checks were or were not performed. See [docs/52-security-release-gate-pattern.md](./docs/52-security-release-gate-pattern.md).

Archived Documents trust pattern note, 2026-06-19: this remains a reusable reference if a separate Documents product is ever requalified, but it is not a claim of current ordinary-user availability. See [docs/53-documents-trust-differentiator-pattern.md](./docs/53-documents-trust-differentiator-pattern.md).

Public Trust Center note, 2026-06-19, updated 2026-08-28: public trust works best as a durable proof hub rather than scattered marketing copy. Current launch proof is Learning, Chat continuity, and Linked Devices through Secure Connector; the older document-redaction proof is historical. See [docs/54-public-trust-center-proof-cadence.md](./docs/54-public-trust-center-proof-cadence.md).

Operational Trust Center scorecards note, 2026-06-19: a Trust Center should include last verified date, known limitations, report path, and measured public-safe gates. The pattern is to show security categories and product quality gates without exposing exploit payloads, account identifiers, device identifiers, private screenshots, or connector internals. See [docs/55-operational-trust-center-scorecards.md](./docs/55-operational-trust-center-scorecards.md).

Learning visual and private-compute truth note, 2026-07-10: generated graphs, coordinate plots, and chemistry atom-count boards should be parsed from explicit problem structure, saved as account-scoped learning artifacts, and proved through real staging requests. Linked Devices should lead with owner priority, privacy, readiness, verified contribution, and fallback truth; two direct USB4/Thunderbolt paths should never be described as one automatically combined pipe. See [docs/59-learning-visual-artifacts-and-private-compute-truth.md](./docs/59-learning-visual-artifacts-and-private-compute-truth.md).

Deterministic artifact and Learning recovery note, 2026-07-11: generated code and structured files should pass a type-specific parser and an independent task-fit check before the UI calls them verified. Missing Learning materials should follow an owner-scoped, checksum-backed recovery ladder; uncertain matches stay unrecovered, and irrecoverable sessions leave active views through the documented archive/delete lifecycle. See [docs/60-deterministic-artifact-and-learning-recovery.md](./docs/60-deterministic-artifact-and-learning-recovery.md).

Responsive action-menu and release-gate truth note, 2026-07-12: disclosure menus inside scrollable action rows need opened-state mobile proof because DOM visibility does not prevent ancestor clipping. Revision finalizers should preserve valid user-authored sign-offs, and release gates should normalize presentation details that are not part of the product contract while remaining tied to the exact packaged candidate. See [docs/61-responsive-action-menus-and-gate-truth.md](./docs/61-responsive-action-menus-and-gate-truth.md).

Visible-mode and internal-runtime separation note, 2026-07-12: a user-facing response mode and an internal inference runtime need independent policy switches. Retired explicit requests should resolve to a supported visible mode with no explicit route lock, while governed Auto or Thinking routing may continue using the healthy internal runtime. Release gates must assert the visible-mode contract instead of assuming that any later use of the internal runtime means the retired mode was honored. See [docs/62-visible-mode-and-internal-runtime-separation.md](./docs/62-visible-mode-and-internal-runtime-separation.md).

Location-aware tool latency and mobile-action note, 2026-07-13: browser permission denial must remain distinct from timeout or temporary position failure; live lookups should preserve useful nearby results under a bounded deadline; client wait, first-visible, server, tool, and generation time should be labeled separately; stream retries should replay instead of re-execute; and four response actions should become a two-column mobile grid with word-safe labels. See [docs/63-location-aware-tool-latency-and-mobile-actions.md](./docs/63-location-aware-tool-latency-and-mobile-actions.md).

Safe seeded proof-flow demo note, 2026-06-20, updated 2026-08-28: public proof-flow demos should be synthetic, read-only, and explicit about disabled actions. Current proof covers Learning, Chat continuity, and Linked Devices; the previous Documents flow is archived. See [docs/56-safe-seeded-proof-flow-demo-mode.md](./docs/56-safe-seeded-proof-flow-demo-mode.md).

Trust Center evidence registry note, 2026-06-20: public trust centers work best when major claims map to a structured evidence registry. The pattern is to render public-safe evidence rows on the Trust Center, expose the same rows through a GET-only JSON endpoint, and tie each row to release runs, proof flows, policies, scorecards, limitations, and sanitized reference docs without exposing private payloads or identifiers. See [docs/57-trust-center-evidence-registry.md](./docs/57-trust-center-evidence-registry.md).

Story finalization and scoped Auto-MTP note, 2026-06-25: long creative generation must preserve the requested premise through finalization, and fallbacks should be accepted only when they match the task rather than merely being longer. The same proof discipline now shapes MTP rollout: Auto mode can use MTP for task classes that have passed full app-route proof, while long creative, document, Learning, and other specialized lanes remain on their existing routes until separately proved. See [docs/58-story-finalization-and-scoped-auto-mtp.md](./docs/58-story-finalization-and-scoped-auto-mtp.md).

See [docs/21-quality-guardrails-and-write-path-validation.md](./docs/21-quality-guardrails-and-write-path-validation.md).
See also [docs/22-model-governance-and-admin-surface-guardrails.md](./docs/22-model-governance-and-admin-surface-guardrails.md).
See also [docs/23-access-support-and-donation-boundaries.md](./docs/23-access-support-and-donation-boundaries.md).
See also [docs/24-release-truth-and-canary-gates.md](./docs/24-release-truth-and-canary-gates.md).
See also [docs/25-owner-notification-trust-firewall.md](./docs/25-owner-notification-trust-firewall.md).
See also [docs/26-weather-alert-truth-gates.md](./docs/26-weather-alert-truth-gates.md).
See also [docs/27-maintenance-mode-protocol.md](./docs/27-maintenance-mode-protocol.md).
See also [docs/28-release-runbook-truth-sync.md](./docs/28-release-runbook-truth-sync.md).
See also [docs/31-family-command-center-pattern.md](./docs/31-family-command-center-pattern.md).
See also [docs/32-tutor-intent-anchor-reasoning-guardrails.md](./docs/32-tutor-intent-anchor-reasoning-guardrails.md).
See also [docs/33-study-companion-learning-pattern.md](./docs/33-study-companion-learning-pattern.md).
See also [docs/34-owner-first-release-gates.md](./docs/34-owner-first-release-gates.md).
See also [docs/35-learning-link-truth-and-attachment-context.md](./docs/35-learning-link-truth-and-attachment-context.md).
See also [docs/36-chat-first-home-simplicity-gate.md](./docs/36-chat-first-home-simplicity-gate.md).
See also [docs/37-new-chat-context-starters-and-weather-truth.md](./docs/37-new-chat-context-starters-and-weather-truth.md).
See also [docs/38-public-demo-and-marketing-pack.md](./docs/38-public-demo-and-marketing-pack.md).
See also [docs/39-public-demo-scripts.md](./docs/39-public-demo-scripts.md).
See also [docs/40-public-demo-gallery-and-launch-checklist.md](./docs/40-public-demo-gallery-and-launch-checklist.md).
See also [docs/42-private-answer-engine-governed-routes.md](./docs/42-private-answer-engine-governed-routes.md).
See also [docs/45-learning-mission-control-and-native-mtp-rollout.md](./docs/45-learning-mission-control-and-native-mtp-rollout.md).
See also [docs/46-worksheet-first-tutor-session-layout.md](./docs/46-worksheet-first-tutor-session-layout.md).
See also [docs/47-writing-followup-truth-and-result-ui.md](./docs/47-writing-followup-truth-and-result-ui.md).
See also [docs/48-red-hat-platform-deep-dive.md](./docs/48-red-hat-platform-deep-dive.md).
See also [docs/49-response-quality-golden-pack.md](./docs/49-response-quality-golden-pack.md).
See also [docs/52-security-release-gate-pattern.md](./docs/52-security-release-gate-pattern.md).
See also [docs/53-documents-trust-differentiator-pattern.md](./docs/53-documents-trust-differentiator-pattern.md).
See also [docs/54-public-trust-center-proof-cadence.md](./docs/54-public-trust-center-proof-cadence.md).
See also [docs/55-operational-trust-center-scorecards.md](./docs/55-operational-trust-center-scorecards.md).
See also [docs/59-learning-visual-artifacts-and-private-compute-truth.md](./docs/59-learning-visual-artifacts-and-private-compute-truth.md).
See also [docs/60-deterministic-artifact-and-learning-recovery.md](./docs/60-deterministic-artifact-and-learning-recovery.md).
See also [docs/61-responsive-action-menus-and-gate-truth.md](./docs/61-responsive-action-menus-and-gate-truth.md).
See also [docs/63-location-aware-tool-latency-and-mobile-actions.md](./docs/63-location-aware-tool-latency-and-mobile-actions.md).
See also [docs/62-visible-mode-and-internal-runtime-separation.md](./docs/62-visible-mode-and-internal-runtime-separation.md).
See also [docs/56-safe-seeded-proof-flow-demo-mode.md](./docs/56-safe-seeded-proof-flow-demo-mode.md).
See also [docs/57-trust-center-evidence-registry.md](./docs/57-trust-center-evidence-registry.md).
See also [docs/58-story-finalization-and-scoped-auto-mtp.md](./docs/58-story-finalization-and-scoped-auto-mtp.md).

## Hardware Lab at a Glance

| Hardware lane | Role | Excels At | Public-safe lesson |
|---|---|---|---|
| **Strix Halo / Ryzen AI Max+ 395, 128 GB** | OpenShift AI worker node | cluster-side inference, GGUF model tests, local NVMe model cache, OpenShift AI/KServe-style serving, multi-user service behavior | local AI becomes platform infrastructure when it joins OpenShift as a governed worker |
| **MacBook Pro M5 Max, 128 GB** | Apple Silicon Linked Device | OCR, AI Vision, MLX/Metal models, GPT-OSS 120B class tests, private image workflows | Apple Silicon is a strong private high-memory lane, especially for document/photo-heavy workflows |
| **Compact OpenShift nodes** | app/data/storage/control-plane baseline | routes, web/API replicas, PostgreSQL, ODF/Ceph, automation, fallback | specialized AI hardware works better when the platform underneath is already stable |

The Strix Halo unit and the M5 Max are complementary. The Strix Halo lane is the cluster-serving worker. The M5 Max lane is the private Apple Silicon endpoint. Thunderbolt 5 makes the lab workflow fast enough to move large artifacts and validation payloads without treating ordinary LAN paths as the bottleneck.

See [docs/14-hardware-and-model-lab.md](./docs/14-hardware-and-model-lab.md).

## Red Hat Technologies Used

- **Red Hat OpenShift**: platform foundation, routes, deployments, services, namespaces, operators, rollout discipline, and private application hosting.
- **Red Hat OpenShift AI**: model serving, KServe concepts, workbench and evaluation patterns, and model-lab validation.
- **Red Hat OpenShift Virtualization**: broader platform capability for VM workloads where private AI deployments need VM and container workloads side by side.
- **Red Hat Ansible Automation Platform**: operational automation, health snapshots, repeatable platform actions, and demo-friendly runbooks.
- **Event-Driven Ansible**: event-driven operations, release hooks, and alert or webhook response patterns.
- **ODF / Ceph**: durable storage patterns for platform state, document storage, workspace storage, and model-serving persistence.

Product names are used factually. This repository does not imply Red Hat endorsement of TryNessa AI.

For a deeper public-safe explanation of how these products work together, see [docs/48-red-hat-platform-deep-dive.md](./docs/48-red-hat-platform-deep-dive.md).

## Hardware and Inference Lanes

The reference architecture discusses several public-safe inference lanes:

- **OpenShift / Strix Halo lane**: cluster-side accelerated inference using a high-memory AMD Ryzen AI Max+ 395 / Strix Halo class node.
- **Apple Silicon Linked Device lane**: private user-approved compute on Apple Silicon, with M3 Max as a prior reference and M5 Max 128 GB unified memory as the current high-memory reference for OCR, vision, MLX/Metal, and GPT-OSS 120B class testing.
- **CPU historical lane**: a useful baseline for understanding why acceleration and routing discipline matter.
- **BYO-AI lane**: user-controlled external providers, only by explicit user choice and never as a silent fallback when privacy forbids it.

Apple Silicon Linked Devices are not OpenShift workers or KServe pods. They are private linked compute endpoints governed by Nessa policy and user approval.

## Model Lab and Hugging Face Workflow

Nessa treats model selection as an engineering loop, not a one-time download.

Public-safe model-lab steps:

1. find candidate models on Hugging Face, vendor docs, or open model announcements
2. check license, intended use, model card constraints, and artifact format
3. decide the likely lane: Strix Halo, Apple Silicon, CPU fallback, OpenShift AI/KServe, or BYO provider
4. test the actual runtime: Ollama, `llama.cpp`, MLX/Metal, or KServe-style serving
5. measure cold load, warm load, time-to-first-token, token cadence, task quality, OCR/vision behavior, and safety behavior
6. promote only after staging proof

Representative public-safe model families include Qwen, Qwen VL, Gemma, DeepSeek R1 distilled models, GPT-OSS 120B, FLUX/MLX image models, and embedding models. The current public Gemma 4 answer is `gemma4:26b` on the cluster lane, with `gemma4:e4b-mlx` tracked on the Apple Silicon / MLX lane.

See [docs/20-models-and-model-lab.md](./docs/20-models-and-model-lab.md), [docs/14-hardware-and-model-lab.md](./docs/14-hardware-and-model-lab.md), and [docs/11-benchmark-results.md](./docs/11-benchmark-results.md).

## Linked Devices and Private Compute

Linked Devices are a public-safe pattern for user-owned private compute:

- users approve whether a device participates
- the product should show health and readiness truthfully
- explicit selection should fail closed when unavailable
- premium or private labels must not silently fall back to a different route
- device and connector internals should not be published

See [docs/04-linked-devices-public-pattern.md](./docs/04-linked-devices-public-pattern.md) and [docs/05-secure-connector-public-boundary.md](./docs/05-secure-connector-public-boundary.md).

## Archived Smart Home and Home Assistant Pattern

This historical reference pattern described a Nessa Smart Home surface that answered simple household questions quickly. Smart Home is not part of the current ordinary-user offer:

- is the internet okay?
- are cameras and core devices reachable?
- what changed since the last check?
- can a parent see the important status without becoming a network engineer?

Home Assistant is the upstream open-source smart-home project used by that pattern. TryNessa recognizes and links upstream projects plainly instead of presenting community work as TryNessa-owned work.

See [docs/15-smart-home-and-home-assistant.md](./docs/15-smart-home-and-home-assistant.md).

## Archived NessaClaw / OpenClaw-Compatible Workspace Pattern

NessaClaw was the name used for a guarded private agent-workspace experiment. It is not part of the current ordinary-user offer; the reference is retained for possible future owner-only requalification.

OpenClaw is the upstream open-source project: https://github.com/openclaw/openclaw

The historical pattern added a TryNessa layer for authentication, entitlement, policy, storage, audit, safety, and kill-switch controls.

Public positioning:

- use **NessaClaw** for the Nessa product name
- use **OpenClaw** for the upstream project
- users interact with Nessa, not a raw OpenClaw route
- safe WebChat and read-only skills come first
- first paint should be three safe mission buttons plus an obvious stop button
- advanced controls should stay one tap away, not above the fold
- high-impact tools remain locked unless separately approved and validated

See [docs/09-nessaclaw-openclaw-compatible-workspaces.md](./docs/09-nessaclaw-openclaw-compatible-workspaces.md).
See also [docs/16-nessaclaw-design-philosophy.md](./docs/16-nessaclaw-design-philosophy.md).

## Learning and Family Safety Principles

Learning / Homework Buddy is a core product pillar. Public docs describe the philosophy, not the proprietary implementation.

The public pattern is:

- teach, do not only answer
- guide step by step
- preserve age and family appropriateness
- support worksheet/photo context and attachments inside Learning or Chat with privacy-first routing where available
- treat trust failures as P0 defects
- anchor help to the specific visible problem and correct OCR/vision ambiguity before answering
- turn worksheets into a short plan and visible problem focus before launching into generic help
- give parents a progress recap without dumping private student chat transcripts
- avoid publishing lesson-state schemas, prompt chains, parsers, anti-cheat logic, or tutor flow mechanics

See [docs/07-learning-and-family-safety.md](./docs/07-learning-and-family-safety.md), [docs/33-study-companion-learning-pattern.md](./docs/33-study-companion-learning-pattern.md), and [docs/FAMILY_AI_SAFETY_PATTERNS.md](./docs/FAMILY_AI_SAFETY_PATTERNS.md).

## Public-Safe Documentation Boundary

The short version:

- share ingredients, kitchen layout, safety rules, quality checks, and lessons learned
- do not share the secret recipe, proprietary timing, production credentials, full clone path, or commercially defensible implementation details

Start with [docs/00-public-scope-and-redactions.md](./docs/00-public-scope-and-redactions.md).

## Repo Map

Primary public reference docs:

- [docs/00-public-scope-and-redactions.md](./docs/00-public-scope-and-redactions.md)
- [docs/01-architecture-overview.md](./docs/01-architecture-overview.md)
- [docs/02-red-hat-stack.md](./docs/02-red-hat-stack.md)
- [docs/03-inference-lanes.md](./docs/03-inference-lanes.md)
- [docs/04-linked-devices-public-pattern.md](./docs/04-linked-devices-public-pattern.md)
- [docs/05-secure-connector-public-boundary.md](./docs/05-secure-connector-public-boundary.md)
- [docs/06-byo-ai-public-pattern.md](./docs/06-byo-ai-public-pattern.md)
- [docs/07-learning-and-family-safety.md](./docs/07-learning-and-family-safety.md)
- [docs/08-ocr-ai-vision-public-pattern.md](./docs/08-ocr-ai-vision-public-pattern.md)
- [docs/09-nessaclaw-openclaw-compatible-workspaces.md](./docs/09-nessaclaw-openclaw-compatible-workspaces.md)
- [docs/10-validation-and-release-discipline.md](./docs/10-validation-and-release-discipline.md)
- [docs/11-contributing.md](./docs/11-contributing.md)
- [docs/12-license-and-attribution.md](./docs/12-license-and-attribution.md)
- [docs/14-hardware-and-model-lab.md](./docs/14-hardware-and-model-lab.md)
- [docs/15-smart-home-and-home-assistant.md](./docs/15-smart-home-and-home-assistant.md)
- [docs/16-nessaclaw-design-philosophy.md](./docs/16-nessaclaw-design-philosophy.md)
- [docs/17-hardware-and-model-lab.md](./docs/17-hardware-and-model-lab.md)
- [docs/18-camera-ux-design.md](./docs/18-camera-ux-design.md)
- [docs/29-dual-sideband-transfer-pattern.md](./docs/29-dual-sideband-transfer-pattern.md)
- [docs/44-structured-recipe-discovery-pattern.md](./docs/44-structured-recipe-discovery-pattern.md)
- [docs/60-deterministic-artifact-and-learning-recovery.md](./docs/60-deterministic-artifact-and-learning-recovery.md)

Diagrams:

- [docs/diagrams/nessa-reference-architecture.md](./docs/diagrams/nessa-reference-architecture.md)
- [docs/diagrams/inference-lanes.md](./docs/diagrams/inference-lanes.md)
- [docs/diagrams/linked-devices-pattern.md](./docs/diagrams/linked-devices-pattern.md)
- [docs/diagrams/nessaclaw-boundary.md](./docs/diagrams/nessaclaw-boundary.md)

Supplemental sanitized historical docs and examples:

- `docs/03-core-only-phase.md` through `docs/13-cost-analysis.md`
- `docs/FAMILY_AI_SAFETY_PATTERNS.md`
- `examples/openshift`
- `examples/aap`
- `examples/notebooks`

## Contributing

Useful contributions include docs improvements, diagrams, benchmark-harness improvements, public-safe Red Hat/OpenShift patterns, sanitized examples, and typo fixes.

Do not submit secrets, private topology, production configuration, account data, connector internals, raw route dumps, customer screenshots, bypass techniques, or requests to expose proprietary product logic.

See [docs/11-contributing.md](./docs/11-contributing.md).

## License and Attribution

This repository is licensed under the Apache License 2.0. It covers only the public-safe reference architecture materials, examples, diagrams, and documentation in this repository.

It does not publish or license the private TryNessa.com product source code, Secure Connector internals, production configuration, tenant logic, private routing heuristics, account flows, proprietary Learning/Homework Buddy implementation, secrets, credentials, or private infrastructure.

TryNessa recognizes the open-source projects referenced by current and archived patterns, including Home Assistant and OpenClaw. Archived NessaClaw references describe a guarded TryNessa integration pattern while OpenClaw remains the upstream project. Archived Smart Home references used Home Assistant where practical; Home Assistant remains its own open-source project. Preserve upstream license notices when third-party material is copied or adapted.

Red Hat, OpenShift, OpenShift AI, OpenShift Virtualization, Ansible Automation Platform, Event-Driven Ansible, and related marks are trademarks of Red Hat, Inc. Product names are used factually.

See [docs/12-license-and-attribution.md](./docs/12-license-and-attribution.md).

## Security / Responsible Disclosure

Do not open public issues with secrets, private route names, user data, connector tokens, authentication material, exploit details, or bypass recipes.

For sensitive reports, contact the maintainer privately through the channels listed on the public Nessa sites.

## Links

- [TryNessa.com](https://TryNessa.com)
- [NessaAi.com](https://NessaAi.com)
- [NessaBot.com](https://NessaBot.com)
