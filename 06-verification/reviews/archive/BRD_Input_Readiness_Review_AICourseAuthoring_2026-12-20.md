# Input Requirement Readiness Review: AI-Assisted Course Authoring on Odoo

**Date:** 2026-12-20 · **Reviewer:** Claude, for BA Team · **Sources reviewed:** 3 · **Target deliverables:** BRD, BPMN (as-is / to-be)

> Scope of this review: only the raw inputs in `Input Documents/`. The earlier outputs are **not** counted as sources, because they were derived from these same inputs:
> - `Output Documents/BRD-AI-Course-Authoring.md` (v0.1);
> - `Output Documents/BRD-AI-Course-Authoring-v0.2.md`;
> - `Document Review Reports/BRD-Readiness-Review.md` (a review of the v0.1 draft).
>
> Gap IDs here follow that earlier review where the gap is the same, so the two reports can be read together.

## 1. Executive summary

- **Overall verdict:** **Not ready** for the BRD.
- **Rationale:**
  - The inputs are a single, short ideas note (S1). It states the context, the intent, the course types, the main obstacles and the team's wishes clearly. That is enough to sketch problem, scope and a to-be flow.
  - But S1 has no date, no author and no confirming authority. It contains **no measurable objective, no sponsor, no sign-off authority, no budget, no deadline and no cost/benefit**.
  - Core row **BRD-23 (approval and sign-off)** is Missing. By the skill's rule, a missing sponsor or sign-off row means Not ready.
  - No band override is applied.
- **Top 5 blocking gaps:**
  - **G-01:** Sponsor, approvers and sign-off process are not identified, and S1 has no author or confirmation.
  - **G-03:** No KPI, baseline, target or date for "shorten the time to launch a course". "Launch" is not defined.
  - **G-04:** Scope is not confirmed: whether course sales are part of it, which course is the pilot, and when the English skills are delivered.
  - **G-10:** No authoritative regulation document, and no full scoring rules for exam-type courses.
  - **G-13:** No budget, deadline, funding status or expected benefits.
- **Can start now, under which assumptions:**
  - A **draft** problem statement and scope (BRD-03, BRD-05, BRD-06).
  - A **hypothetical** to-be process sketch for workshop use (BP-01 to BP-05).
  - The question list for a sponsor interview (§6).
  - Nothing here should be presented as decided.

### Readiness by deliverable

| Deliverable | Elements checked | Covered | Partial | Missing | Conflicting | N/A | Readiness % | Verdict | Missing Core elements |
|---|---|---|---|---|---|---|---|---|---|
| BRD | 23 | 0 | 16 | 7 | 0 | 0 | **34.8%** (16/46) | **Not ready** | BRD-23 |
| BPMN (as-is / to-be) | 13 | 0 | 11 | 2 | 0 | 0 | **42.3%** (11/26) | **Conditionally ready** (to-be as a hypothesis) | BP-06, BP-11 |

## 2. Source register

| ID | Title | Type | Date / version | Author / speakers (roles) | Covers | Access status | Reliability / notes |
|---|---|---|---|---|---|---|---|
| S1 | `context.md`: "Ý tưởng & yêu cầu ban đầu (chưa xử lý)" (initial ideas and requirements, unprocessed) | Ideas note (Vietnamese) | **Undated** (file last changed 2026-12-17); no version | **No author.** Written as "chúng tôi / nhóm" ("we / the team"), most likely the client team. | §1 context; §2 intent; §3 course types and obstacles; §4 final wishes and requested documents | Read | **The only business source.** Self-labelled "chưa xử lý" (unprocessed). Statements and wishes, **no decisions**. |
| S2 | `system-overview.md`: Odoo Community 20.0 overview | Platform description | 2026-12-11 | BA Team | What Odoo is, who it serves, Community vs Enterprise | Read | **Background only.** No business requirements for this initiative. |
| S3 | `use-cases.md`: Odoo CE 20.0 use-case catalog | Platform catalog | 2026-12-11 | BA Team | eLearning rows (publish courses; enroll, quizzes, certifications) and Surveys rows (surveys/quizzes; results, certifications) | Read | **Background only.** Catalog level, "not yet traced to the code". Supports that eLearning and Survey exist. Does not confirm the limits S1 §3 claims. |

No links, images or transcripts were provided.

**Statement analysis (S1):**

| Kind | Count | Content |
|---|---|---|
| Decisions | 0 | — |
| Statements | 7 | S1 §1 (context, small team); §2 (no rebuild of website or sales, AI helps draft, upload to Odoo); §3 (critical-question rule, Odoo % scoring, yearly rule changes, English skill limits) |
| Wishes | 2 | S1 §4 (human review before learners; a three-part document set) |
| Open points | 1 | S1 §3 ("nội dung luật lệ… cần kiểm tra kỹ": rule content needs careful checking, with no owner) |
| Action items | 0 | — |
| Disagreements | 0 | — |

## 3. Output content checklist

### 3.1 BRD

| Ref | Output section / element | Level | Status | Evidence (source + location) | Content present in inputs | **Content missing for this section** | Gap ID |
|---|---|---|---|---|---|---|---|
| BRD-01 | Document control (authors, reviewers, approvers) | Detail | Missing | none | n/a | Author and date of S1. Names and roles of the BRD reviewers and approvers. | G-01 |
| BRD-02 | Executive summary | Derived | Partial | from S1 §1–§2 | Enough to summarize problem and direction | No measurable benefit to state (blocked by BRD-04). Problem statement not confirmed (BRD-03). | G-02 |
| BRD-03 | Background and problem statement | Core | Partial | S1 §1, §3 | Startup with an Odoo shop expanding into education. Small team, no training experience. Manual course building is slow and error-prone. Exam-rule, regulation-change and English-skill obstacles. | **Evidence or figures** of the pain (any course attempted, time taken, errors). **Why now** (demand, revenue goal). Sponsor confirmation. | G-02 |
| BRD-04 | Business objectives and success metrics | Core | Partial | S1 §2 ("rút ngắn thời gian ra mắt một khóa học mới": shorten the time to launch a new course) | One directional objective (shorter launch time). Implied aims: fewer errors (S1 §1), several course types (S1 §3), human review (S1 §4). | **KPI definition** for launch time (start and end points). **Baseline** (current or estimated manual time per course). **Target and date.** Error-rate target. Number of course types wanted. **Owner** of each objective. | G-03 |
| BRD-05 | Scope: in scope | Core | Partial | S1 §2, §3, §4 | AI summarizes, orders lessons, drafts questions and answers. Upload to Odoo eLearning/Survey. Human review. Special exam rules. Course types: driving test, English, short skills. | Sponsor confirmation. **Course sales** (prices, payment, enrolment) in or out: S1 §1 "bán khóa học" (selling courses) vs §2 "không xây dựng lại hệ thống bán hàng" (no rebuild of the sales system). **Pilot course.** **Phasing.** | G-04 |
| BRD-06 | Scope: out of scope | Core | Partial | S1 §2 | Explicit: no rebuild of the website or sales system | Whether English **Speaking/Writing/Listening** are excluded or deferred. S1 §3 names them as gaps, and §4 asks only for an assessment. Sponsor confirmation. | G-04 |
| BRD-07 | Stakeholders | Core | Partial | S1 §1, §2, §4 | Roles named: startup (customer), "người làm nội dung" (content creator), "người/giáo viên" (person or teacher who reviews), "học viên" (learner), team members | **Sponsor / decision-maker** not named. Reviewer in-house or external. Sales/shop operations and Odoo administrator not mentioned. Interest and influence not stated. | G-05 |
| BRD-08 | RACI / responsibilities | Detail | Missing | none | n/a | Who is responsible and accountable for drafting, review, regulation checks, uploading to Odoo and publishing. Product owner of the course line. | G-05 |
| BRD-09 | Current state (as-is) summary | Core (changes how work is done) | Partial | S1 §1 | No course process exists. S1 describes the manual way hypothetically (read → write lessons → type questions into Odoo). The Odoo shop is running. | Whether any course was actually built by hand. Volumes (courses, lessons, questions). Current content tools. | G-06 |
| BRD-10 | Future state (to-be) summary | Core | Partial | S1 §2, §4 | High-level flow: put documents in → AI summarizes, orders and drafts questions → human reviews → upload to Odoo via import file or tool | Order of steps and performer per step. Where the regulation check sits. End of the process (publish or open for sale). | G-07 |
| BRD-11 | Business requirements | Core | Partial | S1 §2–§4 | Capability-level needs can be derived: drafting, review, upload, special scoring, regulation checks, several course types, English skills | **No priorities. No owner** has confirmed any need. | G-08 |
| BRD-12 | Stakeholder requirements | Detail | Partial | S1 §3, §4 | Reviewer: see AI content before learners (§4). Learner (English): record voice for pronunciation, essays graded, audio listening (§3). Content creator: avoid re-typing (§2). | Learner needs beyond English (devices, certificates, explanations). Needs of sales/shop and the Odoo administrator. None confirmed by the groups themselves. | G-09 |
| BRD-13 | Business rules and policies | Detail | Partial | S1 §3, §4 | Critical-question rule (by driving-test example). Rules change yearly. Human review before learners. | **Authoritative regulation document** (driving-test rules in force). Full scoring values (pass mark, number of questions and critical questions, time limit). Review approval criteria. | G-10 |
| BRD-14 | Data and reporting needs | Detail | Missing | none | n/a | Reports the business wants (production status, pending reviews, learner pass rates, course revenue). Owner of the question bank. | G-11 |
| BRD-15 | Non-functional expectations (business level) | Detail | Missing | none | n/a | Rights to use source documents. Confidentiality of material given to AI. Learner personal-data obligations. Approval record. Course language(s). | G-12 |
| BRD-16 | Assumptions | Detail | Partial | S1 §1, §2 (implicit) | Implicit only: eLearning and Survey can be used on the existing Odoo; source documents exist; AI output is good enough to review | Assumptions stated explicitly, with an owner to validate each | G-14 |
| BRD-17 | Constraints | Core | Partial | S1 §1–§3 | Small team without training experience. No rebuild of website or sales. Existing Odoo with eLearning + Survey. Odoo default scoring is %. No voice recording or essay grading. Rules change yearly. | **Budget. Deadline.** Staff capacity. Odoo edition and version. Verification of the Odoo limits S1 states (S3 does not confirm them at code level). | G-13, G-14 |
| BRD-18 | Dependencies | Detail | Partial | S1 §2, §4 | Existing Odoo platform; an AI tool (Claude Code named as an option); reviewers | AI tool chosen, plus cost and licence. Whether eLearning/Survey are installed. Source of current regulations. | G-14 |
| BRD-19 | Risks and mitigations | Detail | Partial | S1 §3, §4 | Risks implied: AI mistakes ("tránh AI làm nhầm", avoid AI mistakes, §4), out-of-date regulations, wrong scoring, English gaps (§3). Mitigation implied for AI mistakes (human review). | Likelihood, impact and owner per risk. Sponsor's view of the top risks. | G-15 |
| BRD-20 | Cost / benefit or business case | Detail (Core if funding not approved; status unknown) | Missing | none | n/a | Budget, cost estimate (AI, reviewer time, Odoo setup), expected revenue or time saved. Funding status. | G-13 |
| BRD-21 | Success criteria / benefits realisation | Detail | Missing | none | n/a | How and when the sponsor will judge success (for example after a pilot course), and who reports | G-03 |
| BRD-22 | Glossary | Detail | Partial | S1 §2–§4 | Terms used consistently. "Điểm liệt" (critical question) explained by example (§3). | Agreed definitions for "ra mắt khóa học" (course launch), "kiểm duyệt" (review) and its pass criteria, and "khóa kỹ năng ngắn hạn" (short skills course) | G-16 |
| BRD-23 | Approval and sign-off | Core | **Missing** | none | n/a | **Who signs off** the BRD and the sign-off process | G-01 |

**Summary line:** 23 elements · 0 Covered · 16 Partial · 7 Missing · 0 Conflicting · 0 N/A · Readiness **34.8%** · Missing Core: **BRD-23**

### 3.2 BPMN (as-is / to-be)

The process is "produce and publish a new course":
- **As-is** is only a hypothetical manual way (no real process exists).
- **To-be** is the content creator + AI + reviewer + Odoo flow.

| Ref | Output element | Level | Status | Evidence | Content present in inputs | **Content missing** | Gap ID |
|---|---|---|---|---|---|---|---|
| BP-01 | Process name, purpose and boundaries | Core | Partial | S1 §2 | Starts with "đưa tài liệu vào" (putting documents in) and ends with content on Odoo | End point: published, open for sale, or first learner? Is sales or enrolment part of it? | G-07 |
| BP-02 | Start event(s) / trigger | Core | Partial | S1 §2 (implied) | A content creator has source documents | Who decides to open a new course. The trigger for updating a course when regulations change. | G-07 |
| BP-03 | Participants: pools and lanes | Core | Partial | S1 §2, §4 | Content creator, AI, person or teacher reviewer, Odoo (eLearning/Survey), learner | Who uploads to Odoo. Reviewer in-house or external. Final publish approver. | G-05 |
| BP-04 | Activities in sequence, with performer | Core | Partial | S1 §2–§4 | Input documents → summarize → order lessons → draft questions and answers → review → upload (import file or tool) | Position and performer of the regulation check. Step for configuring the exam scoring rules. Performers not confirmed. | G-07 |
| BP-05 | Gateways: decisions and their conditions | Core | Partial | S1 §3, §4 | Review approve or reject (implied). Branching by course type (standardized exam / language / skills). | Approval criteria. Review per item or per course. Exact branching conditions. | G-17 |
| BP-06 | Exceptions, loops and escalations | Core (to-be) | **Missing** | none | n/a | Rejection loop (redraft by AI or fix by hand; maximum rounds). Regulation change after publication. Reviewer absent or overloaded. Unusable AI output. | G-17 |
| BP-07 | End events / outcomes | Core | Partial | S1 §2, §4 | Success: course available to learners | Cancelled, rejected, and withdrawn-after-a-rule-change outcomes | G-17 |
| BP-08 | Data objects and documents | Detail | Partial | S1 §2 | Source documents, summaries, lesson outline, question and answer list, import file | Formats of the source documents. A sample set. | G-18 |
| BP-09 | Systems touched per step | Detail | Partial | S1 §2; S3 eLearning and Surveys rows | Odoo eLearning, Odoo Survey, an AI tool, "file import hoặc công cụ hỗ trợ như Claude Code" (an import file or a helper tool such as Claude Code) | Manual vs system steps. Chosen AI tool. | G-18 |
| BP-10 | Message flows to external parties | Detail | Partial | S1 §3 | External: the regulation-issuing authority (implicit), learners | How regulation changes are received. Whether external experts take part in review. | G-10 |
| BP-11 | Timing, volumes and SLAs | Core (the objective is cycle time) | **Missing** | none | n/a | Time per step (manual estimate and target). Review waiting time. Courses per month. Questions per course. | G-03 |
| BP-12 | As-is vs to-be and pain points per step | Core (both diagrams expected) | Partial | S1 §1, §3 | Pain points: slow, error-prone, inexperienced team, scoring, regulation and English limits | As-is is hypothetical only. Pain points not mapped to steps. Decide whether an as-is diagram is needed at all. | G-06 |
| BP-13 | Sub-processes and level of detail | Detail | Partial | S1 §3 | Candidate sub-processes: exam setup with critical questions, regulation check, listening content | Their content. Whether "update a course after a rule change" is a separate process. | G-10 |

**Summary line:** 13 elements · 0 Covered · 11 Partial · 2 Missing · 0 Conflicting · 0 N/A · Readiness **42.3%** · Missing Core: **BP-06, BP-11**

## 4. Cross-check by information domain (A, B, C, D, L, J (high level))

C = Covered · P = Partial · M = Missing · X = Conflicting · N/A = not applicable.

| Domain | C / P / M / X / N/A | Items not already covered by section 3 |
|---|---|---|
| A. Business context and strategy | P | A1 P · A2 P · **A3 M** (no KPI or baseline) · **A4 M** · A5 P · A6 P · A7 P (implicit) · A8 P · A9 P |
| B. Stakeholders | P/M | **B2 M:** sponsor and sign-off. **B3 M:** number of content creators and reviewers; learner profile (age, device, goal). **B5 M:** availability of subject experts (driving instructor, English teacher). |
| C. Current state | P | **C4 M:** volumes. **C5 M:** no sample source documents provided. C2 P: the Odoo shop exists, but its edition, version and installed apps are unknown. |
| D. Future state | P | **D4 M:** no phasing or release expectation. |
| L. Governance | M | **L1 M:** approval process. **L2 M:** change control (Medium per stage weighting). **L3 M:** no prioritisation method. L4 P: terms used but not defined. |
| J. Transition (high level) | M (Medium) | J2: training of content creators and reviewers. J3: pilot and rollout. J4: learner support and content upkeep. J1: N/A (no existing course data to migrate). |

**RUP Inception artifact check:**

| Artifact | Status |
|---|---|
| Vision | Partly (S1 §1–§2) |
| Stakeholder Requests | Partly (S1 §3–§4, unconfirmed) |
| Business Case | Absent |
| Glossary | Absent |
| Risk List | Absent (risks only implied) |
| Use-case model survey | Absent (not expected at this stage) |

→ **Very early Inception.**

## 5. Input quality issues

### 5.1 Conflicts
No direct conflict. One **apparent tension** needs a decision:
- S1 §1 wants to "bán khóa học trực tuyến" (sell online courses).
- S1 §2 rules out "xây dựng lại… hệ thống bán hàng" (rebuilding the sales system).

The likely meaning is to reuse the current sales system. Whether *configuring* course sales is in scope is undecided. Owner: sponsor (G-04).

### 5.2 Ambiguities and undefined terms
- **"Ra mắt khóa học"** (course launch, S1 §2) is the basis of the only objective, but it has no start or end point (G-03).
- **"Người/giáo viên"** (person / teacher, S1 §4): one person or a team, in-house or external (G-05).
- **"Kiểm tra kỹ"** (check carefully, S1 §3): by whom, against which document, how often (G-10).
- **"Nhiều loại khóa học"** (many course types, S1 §3): no list or target count (G-03, G-04).
- **"Khóa kỹ năng ngắn hạn"** (short skills course): not described (G-16).

### 5.3 Assumptions to validate
- eLearning and Survey can be used on the existing Odoo (G-14).
- The Odoo limits in S1 §3 are statements to verify on the live system: percentage-only scoring, no voice recording, no essay grading, awkward audio. S3 is catalog level and does not confirm them (G-14).
- Source documents exist in digital form, and the company may use them (G-12, G-18).

### 5.4 Solution-jumping
- S1 §2 names the delivery mechanism before the needs are agreed: "qua file import hoặc công cụ hỗ trợ như Claude Code" (via an import file or a helper tool such as Claude Code). Record it as an option, not a requirement.
- S1 fixes the platform as **eLearning + Survey** on the existing Odoo. That is a reasonable constraint, but it must be **confirmed by the sponsor as a constraint** (G-08).
- Note that S1 §4 asks for a three-part document set (overall picture, workflow, fit assessment). These are **analysis deliverables**, not business requirements. The BRD should keep them separate (G-08).

### 5.5 Missing stakeholder voices
- **Sponsor:** no decision recorded.
- **Subject experts / reviewers:** driving, English.
- **Learners.**
- **Sales / shop operations.**
- **Odoo administrator.**
- **Finance:** budget.
- **Legal:** copyright of source documents.

### 5.6 Outdated or unauthoritative sources
- S1 is undated and unauthored, and labelled "chưa xử lý" (unprocessed). All its content is Partial evidence at best.
- S2 and S3 are BA-written platform background. They are not project sources.

## 6. Gap list and elicitation plan

| Gap ID | Missing content | Checklist rows it fills | Blocks (deliverables) | Question(s) | Ask whom (role) | Technique | Priority |
|---|---|---|---|---|---|---|---|
| G-01 | Sponsor, approvers, sign-off process. Author and date of S1, and confirmation of its content. | BRD-01, BRD-23 | BRD | 1) Who wrote the ideas note, and do you confirm it as the project's starting point? 2) Who makes final decisions on this project? 3) Who reviews and who signs off the BRD, and how many review rounds? | Startup owner | Sponsor interview | **Critical** |
| G-02 | Evidence of the problem; why now | BRD-02, BRD-03 | BRD | 1) Has the company already tried to build a course by hand? How long did it take, and what went wrong? 2) Why move into education now (customer demand, competitors, revenue goal)? | Startup owner | Sponsor interview | High |
| G-03 | KPI definition, baseline, target and date; per-step timing; success criteria | BRD-04, BRD-21, BP-11 | BRD, BPMN | 1) Does "launch" run from receiving the documents to publishing, or to the first learner or sale? 2) How many working days would a manual course take? What is the target, and by when? 3) What content error level is acceptable? 4) How many courses or course types, by when? 5) After the first course, what decides whether to scale? | Startup owner | Sponsor interview | **Critical** |
| G-04 | Scope confirmation: course sales, pilot course, phasing, English skills | BRD-05, BRD-06 | BRD, BPMN | 1) Is setting up course sales (prices, payment, enrolment) on the existing shop in this project? 2) Which course comes first (which driving licence class, or English)? 3) Are Listening, Speaking and Writing in release 1, or only assessed as future directions? | Startup owner | Sponsor interview | **Critical** |
| G-05 | Named stakeholders, reviewers, RACI, who uploads to Odoo | BRD-07, BRD-08, BP-03 | BRD, BPMN | 1) Who creates content and who reviews it (in-house or external experts), and how many hours a week can they give? 2) Who uploads content to Odoo? 3) Who is accountable for the quality of a course? | Startup owner | Sponsor interview, then RACI workshop | High |
| G-06 | Real as-is (if any) and volumes | BRD-09, BP-12 | BRD, BPMN | 1) Does anyone produce training content today, and with which tools? 2) How many lessons and questions per course? 3) Is an as-is diagram needed, or only to-be? | Content creator, Startup owner | Interview, document analysis | Medium |
| G-07 | To-be: trigger, boundaries, steps and performers | BRD-10, BP-01, BP-02, BP-04 | BRD, BPMN | 1) Who decides to open a new course? 2) Does the process end at publication or at opening for sale? 3) Is the regulation check done before or after AI drafting, and by whom? | Startup owner, content creator, reviewer | To-be process workshop | High |
| G-08 | Confirmed business needs, priorities and owners; the platform constraint; separating analysis deliverables from BRs | BRD-11 | BRD | 1) Which capabilities are must-haves for the first course? 2) Is "existing Odoo with eLearning + Survey" a firm constraint? 3) Who owns each need? | Startup owner | Sponsor interview | High |
| G-09 | Needs per stakeholder group | BRD-12 | BRD | 1) What do learners need (mobile study, certificates, answer explanations)? 2) What do reviewers need to review quickly? 3) What does sales need? | Prospective learners (current shop customers), reviewers, sales | Survey, interviews | Medium |
| G-10 | Authoritative regulation, full scoring rules, change watch, course-update sub-process | BRD-13, BP-10, BP-13 | BRD, BPMN | 1) Which regulation document is in force for each licence class's theory test, and is a replacement coming? 2) Per exam: number of questions, number of critical questions, pass mark, time limit? 3) Who watches for changes, and how are live courses updated? 4) Do English and skills courses have their own pass rules? | Reviewer / driving subject expert, Startup owner | Document analysis, then a scoring decision table | High |
| G-11 | Reporting needs and data ownership | BRD-14 | BRD | 1) What does management want to track: courses in production, pending reviews, pass rates, revenue? 2) Who owns the question bank? | Startup owner | Interview | Medium |
| G-12 | Business-level NFRs: rights, confidentiality, learner data, approval record, language | BRD-15 | BRD | 1) Where do source documents come from, and may they be used in paid courses? 2) May any material not be given to an AI tool? 3) Which personal-data rules apply to learner data? 4) Is a record of who approved what needed? 5) In which language(s) are courses taught? | Startup owner (legal advice if available) | Interview, NFR checklist | Medium |
| G-13 | Budget, deadline, funding, cost/benefit | BRD-17, BRD-20 | BRD | 1) What is the budget for the project and for monthly AI costs? 2) What are the deadlines for the documents and the first course? 3) Is funding approved? 4) What revenue or savings are expected? | Startup owner | Sponsor interview | High |
| G-14 | Explicit assumptions and dependencies: Odoo edition, version and apps; the S1 §3 limits; the AI tool | BRD-16, BRD-17, BRD-18 | BRD | 1) Which Odoo edition and version does the shop run, and who administers it? 2) Are eLearning and Survey installed? 3) Can the S1 §3 limits be confirmed on the live system? 4) Which AI tool, at what cost? | Odoo administrator, Startup owner | Interview, system check | Medium |
| G-15 | Risk likelihood, impact and owners | BRD-19 | BRD | What are the top three risks in the sponsor's view, and who watches each? | Startup owner | Interview | Low |
| G-16 | Agreed glossary | BRD-22 | BRD | Define "launch", "review pass" and "short skills course" (with examples) | Startup owner, reviewer | Glossary review | Low |
| G-17 | Review criteria, rejection loop, end events, rule change after publication | BP-05, BP-06, BP-07 (and BRD-13) | BPMN, BRD | 1) When is content "approved": source-faithful, regulation-correct, error-free? 2) On rejection, is it redrafted by AI or fixed by hand, and after how many rounds is it dropped? 3) When rules change after publication, is the course withdrawn or patched? 4) Who covers an absent reviewer? | Reviewer, Startup owner | Scenario workshop ("what happens if…") | High |
| G-18 | Source document formats and samples; systems per step | BP-08, BP-09 | BPMN (detail for the SRS) | 1) In what format are the source documents? 2) Can you share a sample set for the first course? | Content creator | Document analysis | Medium |

**Priority scale:**

| Priority | Meaning |
|---|---|
| Critical | Blocks starting the next deliverable |
| High | Blocks a target deliverable |
| Medium | Needed before sign-off |
| Low | Nice to have |

### Questions by stakeholder

**Startup owner (expected sponsor):** one 60–90 minute interview.
1. Confirm the ideas note. Who decides, reviews and signs off? (G-01)
2. Evidence of the problem; why now? (G-02)
3. Define "launch". Baseline, target and date; acceptable error level; number of course types; success decision after the pilot. (G-03)
4. Course sales in or out? Pilot course? English skills by release? (G-04)
5. Who creates content, who reviews, who uploads to Odoo? (G-05)
6. Must-have capabilities. Is eLearning + Survey a firm constraint? Who owns each need? (G-08)
7. Budget, deadline, funding, expected benefits. (G-13)
8. Reports wanted. Rights, confidentiality, learner data, language. (G-11, G-12)
9. Top risks. (G-15)

**Reviewer / subject expert (driving, English):**
1. Regulation in force and upcoming changes. (G-10)
2. Full scoring rules per exam. (G-10)
3. Approval criteria, rejection loop, handling of rule changes after publication. (G-17)
4. What they need to review quickly. (G-09)

**Content creator:**
1. Current content work and tools; volumes. (G-06)
2. Source formats and a sample set. (G-18)

**Odoo administrator:**
1. Edition, version, installed apps; check the S1 §3 limits. (G-14)

**Prospective learners (current shop customers):**
1. What, where and how they want to learn; certificates. (G-09)

### Documents to request

| Document / artefact | From whom | Fills gaps |
|---|---|---|
| A confirmed (dated, authored) version of the ideas note, or a sponsor decision log | Startup owner | G-01, G-08 |
| Driving-theory test regulation in force, and any upcoming replacement | Reviewer / driving subject expert | G-10, G-17 |
| Sample source documents for the pilot course, with usage-rights information | Content creator, Startup owner | G-12, G-18 |
| Budget and education-line plan or roadmap | Startup owner | G-03, G-13 |
| List of planned courses (type, order, timing) | Startup owner | G-03, G-04 |
| Odoo system information (edition, version, installed apps) | Odoo administrator | G-14 |
| Customer data or learning-demand survey (if any) | Startup owner, sales | G-02, G-09 |

## 7. Draft glossary

| Term | Meaning as used in sources (cite) | Status: defined / undefined / conflicting |
|---|---|---|
| Điểm liệt (critical question) | "sai 1 câu điểm liệt là rớt luôn dù các câu khác đúng hết" (one wrong critical question fails the exam even if every other answer is right) (S1 §3) | Defined by example; needs the regulation (G-10) |
| Khóa trắc nghiệm / ôn thi chuẩn hóa (multiple-choice / standardized exam prep course) | Example: driving test (S1 §3) | Defined by example |
| Khóa kỹ năng ngắn hạn (short skills course) | Named only (S1 §3) | **Undefined** (G-16) |
| Ra mắt khóa học (course launch) | "rút ngắn thời gian ra mắt một khóa học mới" (shorten the time to launch a new course) (S1 §2) | **Undefined**; basis of the objective (G-03) |
| Người làm nội dung (content creator) | Person who puts documents into the AI (S1 §2) | Defined in context |
| Người/giáo viên (reviewer / teacher) | Person who "xem lại nội dung AI tạo ra" (reviews the AI-generated content) before learners study (S1 §4) | Partly defined (G-05) |
| eLearning / Survey | The two Odoo features to reuse (S1 §1). Described in S3. | Defined |
| File import / Claude Code | Possible upload mechanisms (S1 §2) | Solution term; for later stages |
| Nghe / Nói / Viết (Listening / Speaking / Writing) | English skills Odoo does not support well by default (S1 §3) | Defined |

## 8. Recommended next steps

1. **Sponsor interview** with the questions in §6. It closes G-01 to G-05, G-08, G-11 to G-13 and G-15. Record each decision with the decider's name.
2. **Request the documents** in the table above, starting with the driving regulation and a sample source set for the pilot course.
3. **Session with the reviewer / driving subject expert:** build the scoring decision table and the review criteria (G-10, G-17).
4. **In parallel:** sketch a hypothetical to-be BPMN from S1 §2 and use it in a process workshop to close G-07 and G-17, and to collect step timings (G-03 / BP-11).
5. **Put the new material into `Input Documents/`** and re-run this review. The BRD gate (≥ 70% with no Missing Core row) needs at least:
   - BRD-23 present;
   - sponsor-confirmed objectives with baselines;
   - confirmed scope;
   - budget and deadline.

   Confirmation by the sponsor would also let several rows move from Partial to Covered.
