# Business Requirements Document (BRD): AI-Assisted Course Authoring on Odoo

**Version:** 0.2 | **Status:** Draft | **Author:** BA Team | **Date:** 2026-12-20 | **Sponsor:** Startup owner `[To confirm: name; see OI-01]`

> **How to read this draft.** The only business source is the client team's initial ideas note (S1). It has no date and no author, and no sponsor has confirmed it yet. So every objective, scope item and requirement below is a **proposal for the sponsor to confirm**. Markers used:
> - `[To confirm with <role>]`: a statement taken from S1 that still needs a decision.
> - `[Assumption: …]`: something the BA assumed. Each one is also listed in section 13.
> - `TBD`: a value that is still unknown. Each one has an open item in section 22.

## 0. Document control

| Version | Date | Author | Change summary | Approved by |
|---|---|---|---|---|
| 0.1 | 2026-12-20 | BA Team | First draft from S1 (brd-writer, 12-section template) | Not approved |
| 0.2 | 2026-12-20 | BA Team | Rewritten on the 23-section template. Adds RACI, to-be, gap analysis, stakeholder requirements, NFR expectations, cost/benefit, transition, governance and approval. Moves the three documentation deliverables out of the BRs (to §4.4). Turns the readiness-review gaps into open items. | Not approved |

**Sources used**

| ID | Source | Date | Type |
|---|---|---|---|
| S1 | `context.md`: "Ý tưởng & yêu cầu ban đầu (chưa xử lý)" (initial ideas and requirements, unprocessed) | Undated (file last changed 2026-12-17) | Client team note. **The only business source.** Statements, not decisions. |
| S2 | `system-overview.md`: overview of Odoo Community 20.0 | 2026-12-11 | Platform background only |
| S3 | `use-cases.md`: Odoo use-case catalog (eLearning, Surveys rows) | 2026-12-11 | Platform background only (catalog level, not traced to code) |
| S4 | `BRD-Readiness-Review.md`: readiness review of BRD v0.1 | 2026-12-20 | BA review. Gaps G-01…G-18 become the open items in §22. |

## 1. Executive summary

A small startup already sells online through its own Odoo shop. It now wants to open an education line: training and selling online courses on the same platform, with the Odoo eLearning and Survey apps (S1 §1). The team is small and has no training experience, so building each course by hand would be slow and error-prone. Building by hand means reading source documents, writing lessons, and typing every question and answer into Odoo.

The proposed direction is a production process with three parts:
- AI drafts the course outline, the lessons and the question bank from the source documents.
- A teacher reviews and approves every draft.
- The approved content is loaded onto the existing Odoo platform without re-typing (S1 §2, §4).

The process must also respect special exam rules, such as the driving test's critical questions, and regulations that change each year (S1 §3). The expected benefit is a shorter time to launch each course and fewer content errors. It also reuses the website and sales system the company already has.

**Decision asked of the sponsor:**
1. Confirm the objectives, scope and priorities.
2. Provide the missing baselines, budget and deadline.
3. Name the sign-off roles (§22, OI-01 to OI-05).

## 2. Background and problem statement

**Current situation.** The company runs its online shop on Odoo, with a website, customers and a sales process (S1 §1). It wants to expand into online training and course sales on the same platform, using eLearning and Survey (S1 §1). It wants to offer several course types: driving-test preparation, English, and short skills courses (S1 §3).

**Pain points (expected, since there is no course process yet):**

| # | Pain point | Root cause | Source |
|---|---|---|---|
| P1 | Building a course by hand takes a lot of time. | Every step (reading, writing, typing questions into Odoo) is manual. | S1 §1 |
| P2 | Manual re-typing leads to errors. | Questions and answers are copied by hand. | S1 §1 |
| P3 | The team cannot produce courses at scale. | Small team with no training experience. | S1 §1 |
| P4 | Exam results could be wrong for standardized tests. | Exams such as the driving test fail a learner who misses one critical question. Odoo by default scores only by percentage `[To confirm on the live system; see A-06]`. | S1 §3 |
| P5 | Regulated content can go out of date. | Rules such as driving law can change each year. | S1 §3 |
| P6 | English courses cannot cover all four skills. | By default, Odoo cannot record a learner's voice for pronunciation, cannot grade essays automatically, and makes adding audio awkward `[To confirm; see A-06]`. | S1 §3 |

**Evidence.** No figures exist yet. Nobody has measured how long a manual course takes or how many errors it contains (OI-02, OI-03).

**Why now.** S1 gives the business expansion into education as the reason. The commercial trigger (demand, target revenue, timing) is not stated (OI-02).

## 3. Business objectives and success measures

All objectives are proposals `[To confirm with Startup owner]`.

| ID | Objective (SMART) | KPI | Baseline (date, source) | Target | By when | Owner |
|---|---|---|---|---|---|---|
| OBJ-01 | Shorten the time to launch a new course. | Working days from receiving the source material to the course being published. The definition of "launch" is still to be agreed (OI-03). | TBD: no course has been built yet (OI-03) | TBD (OI-03) | TBD (OI-04) | Startup owner `[To confirm]` |
| OBJ-02 | Reduce content errors that reach learners. | Number of content errors found per course after publication. | TBD (OI-03) | TBD (OI-03) | TBD | Lead reviewer `[To confirm]` |
| OBJ-03 | Offer several course types on the existing platform. | Number of course types live (for example driving test, English, short skills). | 0 (2026-12-20; new business line, S1 §1) | TBD (OI-04) | TBD (OI-04) | Startup owner `[To confirm]` |
| OBJ-04 | Make sure a person checks all AI-generated content before learners use it. | Share of published lessons and questions approved by a reviewer. | N/A (new process) | 100% (from S1 §4: content is reviewed "before learners study") | From the first course | Lead reviewer `[To confirm]` |
| OBJ-05 | Give exam results that follow the official scoring rules. | Share of exam results whose pass/fail matches the official rule, including critical questions. | N/A (new process) | 100% `[Assumption: A-07]` | From the first exam-type course | Lead reviewer `[To confirm]` |

## 4. Scope

### 4.1 In scope

- **Course production with AI help:**
  - summarizing source documents;
  - organizing them into lessons;
  - drafting questions with correct answers (S1 §2).
- **Human review and approval** of all AI-generated content before learners can access it (S1 §4).
- **Publishing approved content** to the existing Odoo platform through the eLearning and Survey apps, without re-typing (S1 §2).
- **Course-specific exam rules**, such as critical questions in the driving test (S1 §3).
- **Checking regulated content** against the rules in force, and updating it when they change (S1 §3).
- **Course types:** standardized test preparation (driving test first, as the example), English, and short skills courses (S1 §3).
- **User groups:** content creators, reviewers or teachers, and learners (S1 §2, §4).

### 4.2 Out of scope

| Exclusion | Reason | Source |
|---|---|---|
| Rebuilding the website | Already exists and is reused | S1 §2 |
| Rebuilding the sales system | Already exists and is reused | S1 §2 |
| Assessing spoken English (voice recording, pronunciation) in this release | Odoo does not support it by default. S1 asks only for an assessment and future directions. | S1 §3, §4 `[To confirm with Startup owner; OI-06]` |
| Automatic grading of written English essays in this release | Same reason as above | S1 §3, §4 `[To confirm with Startup owner; OI-06]` |

**Undecided:** setting up course sales (prices, payment, enrolment) on the existing shop. S1 §1 mentions selling courses, but S1 §2 rules out rebuilding the sales system (OI-05).

### 4.3 Phasing / releases

Not given in S1. Proposed `[Assumption: A-08]`:
- **Release 1:** one pilot course, with the full process (AI drafts, review, publish).
- **Release 2:** more course types.
- **Later:** English Listening, Speaking and Writing, as decided from the fit assessment (PD-03).

The pilot course has not been chosen (OI-05).

### 4.4 Project deliverables (analysis documents)

S1 §4 asks for a document set so that every team member understands the problem. These are deliverables of the analysis work, not lasting business capabilities, so they are listed here rather than as BRs.

| ID | Deliverable | Source |
|---|---|---|
| PD-01 | Overall picture: what the project solves for the startup | S1 §4.1 |
| PD-02 | Collaboration workflow between content creator, AI and Odoo, with the steps and capabilities needed. It includes special exam rules and the review step. | S1 §4.2 |
| PD-03 | Fit assessment: how far Odoo supports each subject (for example English), with suggested future directions | S1 §4.3 |

## 5. Stakeholders

Influence and engagement levels are BA estimates `[To confirm with Startup owner]`.

| Stakeholder / group | Role | Interest | Influence | Engagement |
|---|---|---|---|---|
| Startup owner | Sponsor and decision-maker `[To confirm; OI-01]` | New revenue line; fast launch with a small team | High | Manage closely: approves objectives, scope and budget; signs off the BRD |
| Content creator | Prepares course content with AI help | Less manual work, faster production | Medium | Keep involved: process design, pilot |
| Reviewer / teacher (subject expert) | Checks and approves AI drafts; owns the exam rules | Accurate, trustworthy content | Medium | Keep involved: review criteria, scoring rules |
| Learner | Studies courses and takes exams | Accurate content; fair, correct results | Medium | Consult: needs are not yet gathered (OI-09) |
| Sales / shop operations | Runs the existing shop where courses may be sold | Courses fit the current sales process | Medium | Consult: depends on the decision about course sales (OI-05) |
| Odoo administrator | Maintains the existing Odoo platform | Platform stays stable; apps are configured correctly | Medium | Consult: platform facts (OI-14) |
| Team members (all) | Need to understand the project | Shared understanding | Low | Inform: PD-01 to PD-03 |
| BA Team | Writes and maintains the requirements | Clear, agreed requirements | Medium | Responsible for this BRD |

### 5.1 RACI for key decisions and deliverables

Proposed `[To confirm with Startup owner; OI-07]`. R = Responsible · A = Accountable (exactly one) · C = Consulted · I = Informed.

| Activity | Startup owner | Content creator | Reviewer / teacher | Odoo administrator | BA Team |
|---|---|---|---|---|---|
| Approve this BRD | A | C | C | I | R |
| Decide to open a new course | A | C | C | I | I |
| Prepare source material and AI drafts | I | A/R | C | I | I |
| Check regulated content against the rules in force | I | C | A/R | I | I |
| Review and approve content | I | C | A/R | I | I |
| Define each course's exam scoring rules | C | I | A/R | C | C |
| Load approved content onto Odoo | I | R `[To confirm; OI-07]` | C | A `[To confirm]` | I |
| Publish a course to learners | A | R | C | C | I |
| Produce PD-01 to PD-03 | A | C | C | C | R |

## 6. Current state (as-is)

There is **no course production process today** (S1 §1). As a baseline, S1 describes how a course *would* be built by hand:

```mermaid
flowchart LR
    A[Content creator reads source documents] --> B[Writes lessons by hand]
    B --> C[Writes questions and answers by hand]
    C --> D[Types lessons and questions into Odoo one by one]
    D --> E[Course available to learners]
```

| Item | As-is |
|---|---|
| Systems and tools | Existing Odoo shop (website, customers, sales) (S1 §1). eLearning and Survey are named as the apps to use. Whether they are installed is unknown (OI-14). |
| Volumes | Unknown: number of courses, lessons and questions per course (OI-08) |
| Pain points | P1 and P3 at every step. P2 at steps C and D. P5 at step A, because sources can be out of date. There is no review step, so errors can reach learners. |

## 7. Future state (to-be)

Target process, at business level (S1 §2, §3, §4). The detailed BPMN will be produced with the diagramming skill. The rejection loop, the exception paths and the end events are still open (OI-17).

```mermaid
flowchart LR
    T([Decision to open a new course]) --> A[Content creator gathers source documents]
    A --> B[AI drafts outline, lessons and question bank]
    B --> C{Regulated subject?}
    C -- Yes --> D[Reviewer checks content against the rules in force]
    C -- No --> E[Reviewer reviews drafts]
    D --> E
    E --> F{Approved?}
    F -- No --> G[Correct or redraft]
    G --> E
    F -- Yes --> H[Approved content loaded onto Odoo eLearning / Survey, with course-specific exam rules]
    H --> I([Course published to learners])
```

**What changes, and for whom:**

| Group | Change |
|---|---|
| Content creator | Gathers sources and checks AI drafts, instead of writing and typing everything |
| Reviewer | Gains a formal gate: nothing reaches learners without approval |
| Learner | Gets reviewed content and exam results that follow the official rules |
| Startup owner | Can launch several course types without growing the team at the same rate |

## 8. Gap analysis

| Area | As-is | To-be | Gap | Addressed by (BR ID) |
|---|---|---|---|---|
| Course structure | Built by hand from source documents | AI drafts the outline | Need drafting from source material | BR-01 |
| Lesson content | Written by hand | AI drafts summaries and lessons | Need lesson drafting | BR-02 |
| Questions and answers | Written and typed by hand | AI drafts the question bank | Need question drafting | BR-03 |
| Loading into Odoo | Typed one by one | Loaded without re-typing | Need loading without re-typing | BR-04 |
| Quality control | No review step | Every item reviewed before learners see it | Need a review gate with correction | BR-05, BR-06 |
| Exam scoring | Percentage average only `[To confirm; A-06]` | Course-specific rules, including critical questions | Need course-specific pass/fail rules | BR-07 |
| Regulatory accuracy | Not checked | Checked before publication, updated on change | Need a regulation check and an update path | BR-08, BR-09 |
| Course variety | None | Several course types through one process | Need one repeatable process | BR-10 |
| English skills | Not offered | Reading, grammar, MCQ now; Listening later; Speaking and Writing assessed for the future | Partial platform support | BR-11 to BR-14 |

## 9. Business requirements

All BRs have status **Proposed**: the MoSCoW priority is a BA proposal awaiting the sponsor (OI-10).

| ID | Requirement | Rationale / objective | Priority (MoSCoW) | Source | Status |
|---|---|---|---|---|---|
| BR-01 | The business must be able to produce a draft course outline, with lessons in a logical order, from the source documents. | Removes manual structuring. OBJ-01 | Must | S1 §2 | Proposed |
| BR-02 | The business must be able to produce draft lesson content that summarizes the source documents. | Removes manual writing. OBJ-01 | Must | S1 §2 | Proposed |
| BR-03 | The business must be able to produce a draft question bank, with the correct answer for each question, from the source documents. | Removes manual question writing and typing errors. OBJ-01, OBJ-02 | Must | S1 §2 | Proposed |
| BR-04 | The business must be able to put approved lessons and questions onto the existing Odoo eLearning and Survey apps without re-typing them. | Faster launch, no copy errors. OBJ-01, OBJ-02 | Must | S1 §2 | Proposed |
| BR-05 | The business must make sure no AI-generated content is available to learners until a reviewer has approved it. | Stops AI mistakes from reaching learners. OBJ-02, OBJ-04 | Must | S1 §4 | Proposed |
| BR-06 | The business must be able to correct or reject AI-generated content during review. | Only accurate content is published. OBJ-02, OBJ-04 | Must | S1 §4 | Proposed |
| BR-07 | The business must be able to apply each course's own pass/fail rules, including failing a learner who answers a critical question wrong, whatever the total score. | Results match official exam rules. OBJ-05, OBJ-03 | Must | S1 §3 | Proposed |
| BR-08 | The business must be able to check regulated content against the regulations in force before it is published. | Learners do not study out-of-date rules. OBJ-02 | Must | S1 §3 | Proposed |
| BR-09 | The business must be able to update published regulated content when the regulations change. | Courses stay valid from year to year. OBJ-02 | Must | S1 §3 | Proposed |
| BR-10 | The business must be able to produce different course types (standardized test preparation, English, short skills) through the same production process. | Grows the catalog without a new process per type. OBJ-03 | Must | S1 §3 | Proposed |
| BR-11 | The business must be able to offer English reading, grammar and multiple-choice exercises. | English courses can launch with the skills the platform supports. OBJ-03 | Should | S1 §3 | Proposed |
| BR-12 | The business must be able to offer English listening exercises with audio. | Covers listening. OBJ-03 | Could | S1 §3 | Proposed |
| BR-13 | The business must be able to assess learners' spoken English, including pronunciation. | Covers speaking. OBJ-03 | Won't (this release; assessed in PD-03) | S1 §3, §4 | Proposed |
| BR-14 | The business must be able to assess learners' written English essays. | Covers writing. OBJ-03 | Won't (this release; assessed in PD-03) | S1 §3, §4 | Proposed |

## 10. Stakeholder requirements (business level)

Learner, sales and Odoo administrator needs have not been gathered yet (OI-09). The rows below come only from S1, plus marked assumptions.

| ID | Stakeholder group | Need | Traces to BR | Priority | Source |
|---|---|---|---|---|---|
| SR-01 | Content creator | Hand over source documents and receive drafts that are ready to review, without writing or typing them from scratch. | BR-01, BR-02, BR-03, BR-04 | Must | S1 §2 |
| SR-02 | Reviewer / teacher | Check each AI-generated lesson and question against the source it came from before approving it. | BR-05, BR-06 | Must | S1 §4 `[Assumption: A-09, checking against the source]` |
| SR-03 | Reviewer / teacher | Know which version of the regulations a regulated course is based on. | BR-08, BR-09 | Must | S1 §3 `[Assumption: A-09]` |
| SR-04 | Learner | Receive exam results that follow the official rules of the exam they are preparing for. | BR-07 | Must | S1 §3 |
| SR-05 | Learner (English) | Practise all four English skills. Listening, speaking and writing come later. | BR-11, BR-12, BR-13, BR-14 | Should / Could / Won't (follows the BR) | S1 §3 |
| SR-06 | Startup owner | Know how far Odoo supports each course type, and which developments would close the gaps, before choosing which courses to launch. | BR-10, BR-11 to BR-14 (via PD-03) | Must | S1 §4.3 |

## 11. Business policies and rules (business level)

| ID | Policy / rule | Authority (policy doc, regulation) | Owner |
|---|---|---|---|
| POL-01 | No AI-generated content may be made available to learners until a reviewer has approved it. | Company decision stated in S1 §4 `[To confirm with Startup owner]` | Startup owner |
| POL-02 | In exams with critical questions (for example the driving-theory test), a learner who answers any critical question wrong fails the exam, even if every other answer is right. | Official driving-test regulation in force. The document is not yet provided (OI-11). | Reviewer / teacher |
| POL-03 | Regulated course content must match the version of the regulations in force. Regulations can change each year. | The regulation that applies to each subject (OI-11) | Reviewer / teacher |
| POL-04 | Each exam-type course follows its own official scoring rules: pass mark, number of questions, number of critical questions, time limit. | Official regulation per exam. The values are still unknown (OI-12). | Reviewer / teacher |

The detailed rule catalogue and decision tables belong in the SRS.

## 12. High-level non-functional expectations

These are expectations at business level. Measurable values belong in the SRS.

| Area | Expectation |
|---|---|
| Content accuracy | Accuracy comes before speed. Every published item has been reviewed (POL-01). |
| Legal / copyright | The company must hold the right to use each source document in a paid course (OI-13). |
| Confidentiality | Source material given to the AI tool must stay within what the company allows to be shared with such tools (OI-13). |
| Personal data | Learner data must be handled according to the personal data protection law that applies to the company (OI-13). |
| Traceability of review | The business can show who approved each course and when `[Assumption: A-10]`. |
| Language | Course language(s) are not stated (for example Vietnamese, English, or both) (OI-19). |
| Platform | Runs on the existing Odoo platform without rebuilding the website or sales system (C-02). |

## 13. Assumptions

| ID | Assumption | Impact if false | Owner to validate |
|---|---|---|---|
| A-01 | The eLearning and Survey apps can be installed and used on the existing Odoo platform. | The core approach must change. | Odoo administrator (OI-14) |
| A-02 | Content creators can supply source documents in a digital form the AI tool can read. | Extra digitising effort; OBJ-01 is at risk. | Content creator (OI-18) |
| A-03 | The company has the right to use the source documents in paid courses. | Legal exposure; content must be replaced. | Startup owner (OI-13) |
| A-04 | Reviewers with the right subject knowledge are available in time. | The review gate becomes a bottleneck. | Startup owner (OI-07) |
| A-05 | An AI tool is available at an acceptable cost. | Manual production; OBJ-01 is lost. | Startup owner (OI-15) |
| A-06 | The Odoo limits stated in S1 are accurate (percentage-only scoring; no voice recording; no essay grading; awkward audio). | Gaps and priorities for BR-07 and BR-11 to BR-14 change. | Odoo administrator / BA Team (OI-14) |
| A-07 | The target for OBJ-05 is 100%, because a wrong pass/fail on an official-style exam is unacceptable. | Target must be reset. | Lead reviewer (OI-03) |
| A-08 | Delivery is phased: a pilot course first, then more types, then the English gaps. | Scope and plan change. | Startup owner (OI-05) |
| A-09 | Reviewers need to see the source and the regulation version behind each item to review it properly. | SR-02 and SR-03 change. | Reviewer / teacher (OI-17) |
| A-10 | The business wants a record of who approved each course and when. | NFR is removed. | Startup owner (OI-13) |

## 14. Constraints

| ID | Constraint | Source |
|---|---|---|
| C-01 | Small team with no training experience. | S1 §1 |
| C-02 | The existing website and sales system are reused, not rebuilt. | S1 §2 |
| C-03 | Courses are delivered on the existing Odoo platform with eLearning and Survey `[To confirm with Startup owner that this is a firm constraint]`. | S1 §1, §2 |
| C-04 | By default, Odoo scores tests only as a percentage `[To confirm; A-06]`. | S1 §3 |
| C-05 | By default, Odoo cannot record voice, cannot grade essays, and handles audio awkwardly `[To confirm; A-06]`. | S1 §3 |
| C-06 | Regulations behind some courses can change each year. | S1 §3 |
| C-07 | Budget: TBD. | OI-04 |
| C-08 | Deadline: TBD. | OI-04 |

## 15. Dependencies

| ID | Dependency | Type (internal/external) | Owner | Needed by |
|---|---|---|---|---|
| D-01 | Existing Odoo platform (website, customers, sales) | Internal | Odoo administrator | Release 1 |
| D-02 | AI tool for drafting. S1 names Claude Code or an import file as options. | External | Startup owner | Release 1 |
| D-03 | Availability of reviewers / subject experts | Internal or external (OI-07) | Startup owner | Release 1 |
| D-04 | Official, current regulation documents for regulated subjects | External | Reviewer / teacher | Before the first regulated course |
| D-05 | Source documents for each course, with usage rights | Internal or external | Content creator | Each course |

## 16. Risks

Likelihood values are BA estimates `[To confirm with Startup owner; OI-16]`.

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|---|
| R-01 | The AI produces wrong lessons, questions or answers. | High | High | Mandatory review before publication (POL-01, BR-05, BR-06) | Lead reviewer |
| R-02 | Exam content follows out-of-date regulations. | Medium | High | Regulation check before publication; a named owner watches for changes (BR-08, BR-09, OI-11) | Reviewer / teacher |
| R-03 | Default percentage scoring gives the wrong pass/fail for exams with critical questions. | High | High | Define and test each course's rules before launch (BR-07, OI-12) | Reviewer / teacher |
| R-04 | Too few reviewers slow publication and cancel the time saved. | Medium | Medium | Name the reviewers and plan their capacity (OI-07) | Startup owner |
| R-05 | Gaps in English Listening, Speaking and Writing weaken the English offer. | High | Medium | Launch with the supported skills; plan the gaps from PD-03 (BR-11 to BR-14) | Startup owner |
| R-06 | Source documents are used without the right to do so. | Medium | Medium | Confirm rights before production (OI-13) | Startup owner |
| R-07 | Objectives cannot be proven, because no baseline exists. | High | Medium | Measure the pilot course from start to end (OI-03) | BA Team |

## 17. Cost / benefit summary

S1 gives no figures. Nothing is invented here.

| Item | Content |
|---|---|
| Expected benefits | **Tangible:** less working time per course (OBJ-01); fewer errors (OBJ-02); a new revenue line from course sales (S1 §1). **Intangible:** reuse of the existing platform and customer base (S1 §1, §2); the team can enter education without prior training experience. |
| Cost categories (amounts TBD) | AI tool usage; reviewer or subject-expert time; Odoo configuration and administration; any later development to close the English gaps (PD-03). |
| Payback | TBD (OI-04) |
| Options considered | (a) Build courses fully by hand on Odoo: the rejected baseline, because it is slow and error-prone (S1 §1). (b) AI drafting with human review on the existing Odoo: the proposed option (S1 §2). Other platforms are not considered, because S1 sets the existing Odoo as the platform (C-03). |

## 18. Transition requirements (high level)

| Area | Requirement |
|---|---|
| Data migration | None. No course data exists today. |
| Training and change management | Content creators and reviewers need training in the production process: using the AI tool, the review gate, and loading content onto Odoo `[Assumption: A-08]`. |
| Rollout | A pilot course first, then more course types (A-08, OI-05). |
| Support after go-live | Who answers learner questions, and who keeps courses up to date when regulations change: TBD (OI-07). |

## 19. Success criteria and benefits realisation

| Item | Content |
|---|---|
| When | At the end of the pilot course, then for each new course `[Assumption: A-08]` |
| What is measured | OBJ-01 to OBJ-05 KPIs against the baselines and targets confirmed in OI-03 and OI-04 |
| Who reports | Content creator (launch time); lead reviewer (errors, review coverage, scoring correctness); startup owner (number of course types) `[To confirm; OI-07]` |
| Decision point | After the pilot, the startup owner decides whether to scale to more course types `[To confirm]`. |

## 20. Governance

| Item | Content |
|---|---|
| Sign-off | The startup owner (sponsor) approves the BRD. The lead reviewer is consulted on content and exam rules. Names are TBD (OI-01). |
| Change control | Changes to scope, objectives or BRs after sign-off are raised to the BA Team. The BA Team records the impact. The sponsor decides. |
| Prioritisation | MoSCoW, proposed by the BA Team and confirmed by the sponsor (OI-10). |

## 21. Glossary

| Term | Definition | Source |
|---|---|---|
| Odoo | The business software platform the startup uses for its website, customers and sales | S1 §1, S2 |
| eLearning | The Odoo app for publishing online courses made of lessons | S1 §1, S3 |
| Survey | The Odoo app for quizzes, tests and certifications | S1 §1, S3 |
| Source document | The original material a course is built from (for example a law text or a textbook) | S1 §2 |
| Content creator | The team member who prepares course content from source documents with AI help | S1 §2 |
| Reviewer / teacher | The person who checks and approves AI-generated content before learners see it | S1 §4 |
| Question bank | The set of questions and correct answers used in a course's quizzes and exams | S1 §2 |
| Critical question (*điểm liệt*) | An exam question that fails the learner if answered wrong, whatever the total score | S1 §3 |
| Standardized exam | An exam with fixed official rules, such as the driving-theory test | S1 §3 |
| Launch (a course) | **Not yet defined.** Publication, or first sale (OI-03) | S1 §2 |
| Approved (content) | **Not yet defined.** The criteria are open (OI-17) | — |
| Short skills course | **Not yet defined.** (OI-20) | S1 §3 |
| MoSCoW | Priority scale: Must, Should, Could, Won't (this time) | BA practice |

## 22. Open items

These come from the readiness review (S4, gaps G-01…G-18), plus items new in v0.2. Due dates are relative, because no project dates exist yet.

| ID | Question / gap | Owner | Due | Blocks |
|---|---|---|---|---|
| OI-01 | Who is the sponsor? Who reviews and who signs off this BRD, and through what process? (G-01) | Startup owner | Sponsor interview | §0, §20, §23 (sign-off) |
| OI-02 | Has any course been built by hand already? What triggers the move into education now (demand, revenue target)? (G-02) | Startup owner | Sponsor interview | §2 |
| OI-03 | Define "launch". Give baselines and targets for OBJ-01, OBJ-02 and OBJ-05, the acceptable error level, and step timings. (G-03) | Startup owner, lead reviewer | Sponsor interview; then measure the pilot | §3, §19 |
| OI-04 | Budget, deadline, funding status, expected revenue, and the number of course types wanted by when. (G-03, G-13) | Startup owner | Sponsor interview | §3, §14, §17 |
| OI-05 | Is setting up course sales (prices, payment, enrolment) in scope? Which course is the pilot? Is the phasing in §4.3 confirmed? (G-04) | Startup owner | Sponsor interview | §4 |
| OI-06 | Confirm Won't for English Speaking and Writing in this release, and Could for Listening. (G-04) | Startup owner | Sponsor interview | §4.2, BR-12 to BR-14 |
| OI-07 | Who are the content creators and reviewers (in-house or external), and how much time do they have? Who loads content onto Odoo? Who supports learners? Confirm the RACI. (G-05) | Startup owner | Sponsor interview, then RACI workshop | §5.1, §18 |
| OI-08 | Volumes: courses planned, lessons and questions per course. Current content tools, if any. (G-06) | Content creator | Process workshop | §6 |
| OI-09 | Needs of learners (devices, certificates, answer explanations), sales / shop operations and the Odoo administrator. (G-09) | Startup owner, sales, learners | Survey and interviews | §10 |
| OI-10 | Confirm the MoSCoW priority and owner of each BR. (G-08) | Startup owner | Sponsor interview | §9 |
| OI-11 | Which driving-test regulation is in force? Is a replacement coming? An earlier analysis in this workspace noted a change effective 2027-03-01, which needs confirming. Who watches for changes? (G-10) | Reviewer / teacher | Before the first regulated course | POL-02, POL-03, BR-08, BR-09 |
| OI-12 | Full scoring rules per exam-type course: pass mark, number of questions, number of critical questions, time limit. Rules for English and skills courses. (G-10) | Reviewer / teacher | Scoring-rules session | POL-04, BR-07 |
| OI-13 | Rights to use the source documents; what may be shared with the AI tool; which personal data law applies to learner data; whether an approval record is needed. (G-12) | Startup owner | Sponsor interview | §12, A-03, A-10 |
| OI-14 | Odoo edition and version; whether eLearning and Survey are installed; check the default limits stated in S1 on the live system. (G-14) | Odoo administrator | Before release 1 planning | A-01, A-06, C-04, C-05 |
| OI-15 | Which AI tool, at what cost? (G-14) | Startup owner | Before release 1 planning | D-02, §17 |
| OI-16 | The sponsor's view of the top risks; confirm likelihood and owners. (G-15) | Startup owner | Sponsor interview | §16 |
| OI-17 | Review criteria ("approved"), the rejection loop (redraft by AI or fix by hand, how many rounds), what happens when regulations change after publication, and cover for absent reviewers. (G-17) | Reviewer / teacher | Process workshop | §7, BR-05, BR-06, BR-09 |
| OI-18 | Formats of the source documents; a sample set for the pilot course. (G-18) | Content creator | Before the pilot | A-02 |
| OI-19 | Course language(s): Vietnamese, English, or both. (new) | Startup owner | Sponsor interview | §12 |
| OI-20 | Define "short skills course" and give examples. (G-16, new) | Startup owner | Sponsor interview | §21, BR-10 |

## 23. Approval

| Name | Role | Decision (Approve / Approve with comments / Reject) | Date | Signature |
|---|---|---|---|---|
| TBD (OI-01) | Startup owner (sponsor) | | | |
| TBD (OI-01) | Lead reviewer / teacher (consulted on content and exam rules) | | | |
| BA Team | Author | n/a | 2026-12-20 | |

---

## Appendix A: Traceability (OBJ → BR → SR)

| Objective | Business requirements | Stakeholder requirements |
|---|---|---|
| OBJ-01 Launch time | BR-01, BR-02, BR-03, BR-04 | SR-01 |
| OBJ-02 Content errors | BR-03, BR-04, BR-05, BR-06, BR-08, BR-09 | SR-01, SR-02, SR-03 |
| OBJ-03 Course types | BR-07, BR-10, BR-11, BR-12, BR-13, BR-14 | SR-05, SR-06 |
| OBJ-04 Review coverage | BR-05, BR-06 | SR-02 |
| OBJ-05 Correct exam results | BR-07 | SR-04 |
