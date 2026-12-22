# Business Requirement Document – AI-Assisted Course Authoring on Odoo

## Document Control

| Version | Date | Author | Status | Change Summary |
| ------- | ---- | ------ | ------ | -------------- |
| 0.1 | 2026-12-20 | BA Team | Draft | First draft, written from the initial ideas note (`context.md`). |

## 1. Executive Summary

A small startup runs an online shop on Odoo. It now wants to sell online training courses on the same platform, using the Odoo eLearning and Survey apps. The team is small and has no training experience. Building each course by hand (reading source material, writing lessons, re-typing every question and answer) is slow and error-prone. This project uses AI to draft lessons and question banks from source material. A teacher reviews the drafts before they go onto Odoo. The expected value is a shorter time to launch each new course, fewer content errors, and a clear view of what Odoo can and cannot do for different course types.

## 2. Business Context & Problem Statement

### 2.1 Background

- The company is a small startup. It already runs an online shop on Odoo, with a website, customers and a sales process.
- It wants to expand into education: training and selling online courses on its existing Odoo platform.
- It plans to use two Odoo apps: **eLearning** (courses and lessons) and **Survey** (quizzes and tests).
- It wants to offer several course types, for example driving-test preparation, English, and short skills courses.

### 2.2 Current Process (As-Is) and Pain Points

There is no course production process yet. Without this project, a person would build each course by hand:

1. Read the source documents.
2. Write the lessons.
3. Type every question and answer into Odoo.

Pain points:

| # | Pain point | Source |
| - | ---------- | ------ |
| P1 | Building courses by hand takes a lot of time. | context.md §1 |
| P2 | Re-typing content by hand leads to errors. | context.md §1 |
| P3 | The team is small and has no training experience. | context.md §1 |
| P4 | Standardized exams (such as the driving test) have special scoring rules. Example: one wrong answer on a critical question fails the exam, even if all other answers are right. Odoo by default only scores by percentage. | context.md §3 |
| P5 | Rules for regulated subjects (such as driving law) can change each year, so content can go out of date. | context.md §3 |
| P6 | English needs Listening, Speaking and Writing. By default, Odoo cannot record a learner's voice to assess pronunciation, cannot grade essays automatically, and makes adding audio awkward. | context.md §3 |

### 2.3 Problem Statement

The startup cannot launch new courses quickly or reliably, because building them by hand on Odoo takes a lot of time, invites errors, and needs training experience the team does not have. It also does not know how far Odoo can support different course types, such as exams with special scoring rules or the full set of English skills.

## 3. Business Objectives

| ID | Objective | Measure | Target | Owner |
| -- | --------- | ------- | ------ | ----- |
| BO-01 | Shorten the time to launch a new course. | Time from receiving the source material to publishing the course. | TBD (baseline and target unknown, see Q-01) | TBD |
| BO-02 | Reduce errors in course content. | Number of content errors found after a course is published. | TBD (see Q-04) | TBD |
| BO-03 | Support several course types on the same platform. | Number of course types launched (for example driving test, English, short skills). | TBD (see Q-11) | TBD |
| BO-04 | Make sure a person checks all AI-generated content before learners use it. | Share of published content that a reviewer has approved. | 100% (the input asks for review before learners study) | TBD |
| BO-05 | Give every team member a shared understanding of the project. | The three documents in context.md §4 are complete and reviewed by the team: overall picture, workflow, and fit assessment. | TBD date (see Q-10) | TBD |

## 4. Scope

### 4.1 In Scope

- Using AI to summarize source material, organize it into lessons, and draft questions and answers.
- A review and approval step, done by a person or teacher, before content reaches learners.
- Putting approved content onto the existing Odoo platform using the eLearning and Survey apps.
- Handling course-specific exam rules, such as critical questions in the driving test.
- Checking regulated content against the rules currently in force.
- Several course types: standardized test preparation (such as the driving test), English, and short skills courses.
- An assessment of how far Odoo supports each course type, with suggested future directions.
- A document set: the overall picture, the collaboration workflow (content creator, AI and Odoo), and the fit assessment.

### 4.2 Out of Scope

- Rebuilding the website.
- Rebuilding the sales system.
- English Speaking assessment (voice recording, pronunciation scoring) and automatic grading of written essays in this phase. These are analysed only as future directions (see BR-012, BR-013 and Q-07).

## 5. Stakeholders

| Stakeholder / Role | Interest | Influence (H/M/L) | Involvement |
| ------------------ | -------- | ----------------- | ----------- |
| Startup owner / management | New revenue from courses; fast launch with a small team. | H | Sponsor; approves scope and priorities. |
| Content creator | Less manual work; fast course production. | M | Gives source material to the AI, prepares drafts, loads content onto Odoo. |
| Teacher / reviewer | Correct, trustworthy content. | M | Reviews and approves AI-generated content before publication. |
| Learner | Accurate courses and fair, correct exam results. | M | Studies courses and takes quizzes and exams. |
| Team members (all) | A clear understanding of the problem and the process. | L | Read and use the document set. |
| BA Team | Clear, agreed requirements. | M | Writes and maintains this BRD and the related documents. |

## 6. Business Requirements

Priorities are a BA proposal based on the input. The sponsor must confirm them (see Q-12).

| ID | Requirement | Priority (MoSCoW) | Linked Objective | Source |
| -- | ----------- | ----------------- | ---------------- | ------ |
| BR-001 | The business needs to turn source documents into a draft course outline, with lessons in a logical order, so that content creators do not have to structure each course by hand. | Must | BO-01 | context.md §2 |
| BR-002 | The business needs to summarize source documents into draft lesson content so that the content creator saves writing time. | Must | BO-01 | context.md §2 |
| BR-003 | The business needs to produce a draft list of questions with their correct answers from the source documents so that nobody has to write and type each question by hand. | Must | BO-01, BO-02 | context.md §2 |
| BR-004 | The business needs to put approved lessons and questions onto the existing Odoo eLearning and Survey apps without re-typing them so that courses launch faster and with fewer typing errors. | Must | BO-01, BO-02 | context.md §2 |
| BR-005 | The business needs a person or teacher to review and approve all AI-generated content before learners can access it so that AI mistakes do not reach learners. | Must | BO-02, BO-04 | context.md §4 |
| BR-006 | The business needs reviewers to correct or reject AI-generated content during review so that only accurate content is published. | Must | BO-02, BO-04 | context.md §4 |
| BR-007 | The business needs to apply course-specific scoring rules, including "one wrong critical question fails the exam", so that exam results match the official rules and not only a percentage score. | Must | BO-03 | context.md §3 |
| BR-008 | The business needs to check regulated content against the rules in force, and update it when the rules change, so that learners do not study out-of-date material. | Must | BO-02, BO-03 | context.md §3 |
| BR-009 | The business needs to produce several course types (standardized test preparation, English, short skills) with the same process so that it can grow its course catalog without a new process for each type. | Must | BO-03 | context.md §3 |
| BR-010 | The business needs to offer English reading, grammar and multiple-choice exercises so that English courses can launch with the skills the platform already supports. | Should | BO-03 | context.md §3 |
| BR-011 | The business needs to offer English listening exercises with audio so that English courses cover listening. | Could | BO-03 | context.md §3 |
| BR-012 | The business needs to assess learners' spoken English, including pronunciation, so that English courses cover speaking. | Won't (this phase; future direction) | BO-03 | context.md §3 |
| BR-013 | The business needs to assess learners' written English essays so that English courses cover writing. | Won't (this phase; future direction) | BO-03 | context.md §3 |
| BR-014 | The business needs an assessment of how far Odoo supports each course type, with gaps and suggested future directions, so that management can plan which courses to launch and what to develop next. | Must | BO-03, BO-05 | context.md §4 |
| BR-015 | The business needs a document that explains the overall picture of what the project solves for the startup so that every team member understands the problem. | Must | BO-05 | context.md §4 |
| BR-016 | The business needs a documented workflow between content creator, AI and Odoo, covering special exam rules and the review step, so that everyone knows the steps and who does what. | Must | BO-01, BO-04, BO-05 | context.md §4 |

## 7. Business Rules

| ID | Rule | Source |
| -- | ---- | ------ |
| RULE-01 | No AI-generated content may be made available to learners until a person or teacher has reviewed it. | context.md §4 |
| RULE-02 | In standardized exams with critical questions (for example the driving test), a learner who answers any critical question wrong fails the exam, even if every other answer is right. | context.md §3 |
| RULE-03 | Content based on regulations (for example driving law) must match the version of the rules currently in force. These rules can change each year. | context.md §3 |
| RULE-04 | Courses are delivered on the existing Odoo platform, using the eLearning and Survey apps. The website and sales system are reused as they are. | context.md §1, §2 |

## 8. Assumptions, Constraints & Dependencies

### 8.1 Assumptions

- The eLearning and Survey apps can be installed and used on the existing Odoo platform (see Q-13).
- Content creators can provide the source documents in a form the AI can read (see Q-09).
- The company has the right to use the source documents for paid courses (see Q-09).
- AI-generated content can contain mistakes, so human review is always required.

### 8.2 Constraints

- The team is small and has no experience in training.
- The website and sales system must not be rebuilt.
- By default, Odoo scores tests only as a percentage average.
- By default, Odoo cannot record learners' voices for pronunciation assessment, cannot grade essays automatically, and makes adding audio files awkward.
- Regulated content can change each year.

### 8.3 Dependencies

- The existing Odoo platform (website, customers, sales).
- An AI tool to draft content. The input names Claude Code as an option.
- Reviewers (teachers) being available to check content before publication.
- A reliable, current source for regulated content, such as official driving-test rules.

## 9. Risks

| ID | Risk | Impact (H/M/L) | Mitigation |
| -- | ---- | -------------- | ---------- |
| R-01 | The AI produces wrong lessons, questions or answers. | H | Mandatory human review before publication (RULE-01, BR-005). |
| R-02 | Exam content follows out-of-date rules. | H | Check against the rules in force before publication, and assign an owner to watch for rule changes (BR-008, Q-05). |
| R-03 | The default percentage scoring gives wrong pass/fail results for exams with critical questions. | H | Define each course's scoring rules before launch (BR-007, Q-06), and test results against the official rule. |
| R-04 | Too few reviewers in a small team slow down publication and cancel out the time saved. | M | Name the reviewers and plan their capacity (Q-03). |
| R-05 | Gaps in English Listening, Speaking and Writing reduce the value of English courses. | M | Launch with the supported skills first, and analyse the gaps as future directions (BR-010 to BR-014). |
| R-06 | Using source documents without permission creates legal exposure. | M | Confirm the right to use each source before production (Q-09). |

## 10. Success Criteria / KPIs

| KPI | Baseline | Target | Linked Objective |
| --- | -------- | ------ | ---------------- |
| Time to launch a new course | TBD (Q-01) | TBD (Q-01) | BO-01 |
| Content errors found after publication | TBD | TBD (Q-04) | BO-02 |
| Number of course types launched | 0 | TBD (Q-11) | BO-03 |
| Share of published content approved by a reviewer | N/A | 100% | BO-04 |
| Exam pass/fail results that match the official rule (critical questions) | N/A | All test cases match | BO-03 |
| Document set (overall picture, workflow, fit assessment) completed and reviewed | Not started | Done by TBD date (Q-10) | BO-05 |

## 11. Open Questions

| ID | Question | Raised For (Stakeholder) | Status |
| -- | -------- | ------------------------ | ------ |
| Q-01 | How long would it take to build one course by hand today (the baseline), and what launch time is the target? | Startup owner | Open |
| Q-02 | Which course will be the first (pilot) course? | Startup owner | Open |
| Q-03 | Who will review content: in-house staff or external subject experts? What qualifications must they have, and how much time can they give? | Startup owner | Open |
| Q-04 | What level of content errors is acceptable, and who gives the final approval to publish a course? | Startup owner, Teacher / reviewer | Open |
| Q-05 | Which version of the driving-test rules applies, and who watches for changes? (An earlier analysis in this workspace noted a rule change effective 2027-03-01; this needs confirming.) | Startup owner, Teacher / reviewer | Open |
| Q-06 | What are the full scoring rules for each exam-type course: pass mark, number of critical questions, number of questions, and time limit? | Teacher / reviewer | Open |
| Q-07 | Are English Listening, Speaking and Writing needed in the first phase, or only as future directions? | Startup owner | Open |
| Q-08 | Is setting up course sales (prices, payment) on the existing shop part of this project? The input mentions selling courses but rules out rebuilding the sales system. | Startup owner | Open |
| Q-09 | What source documents will be used (format, language, owner)? Does the company have the right to use them in paid courses? | Startup owner, Content creator | Open |
| Q-10 | What are the budget and the deadline for the project and for the document set? | Startup owner | Open |
| Q-11 | How many courses or course types does the company want to launch, and by when? | Startup owner | Open |
| Q-12 | Does the sponsor agree with the proposed MoSCoW priorities, especially Won't for Speaking and Writing in this phase? | Startup owner | Open |
| Q-13 | Which Odoo edition and version does the shop run? Are eLearning and Survey already installed? | Startup owner | Open |
| Q-14 | Do learners need a certificate when they pass a course or exam? | Startup owner | Open |

## 12. Glossary

| Term | Definition |
| ---- | ---------- |
| Odoo | The business software platform the startup already uses for its website, customers and sales. |
| eLearning | The Odoo app for publishing online courses made of lessons. |
| Survey | The Odoo app for building quizzes, tests and questionnaires, and scoring them. |
| AI | Artificial intelligence tools used to summarize documents and draft lessons and questions. |
| Content creator | The team member who prepares course content from source documents. |
| Reviewer / teacher | The person who checks and approves AI-generated content before learners see it. |
| Source document | The original material a course is built from, such as a law text or a textbook. |
| Question bank | The list of questions and correct answers used in a course's quizzes and exams. |
| Critical question (điểm liệt) | An exam question that fails the learner if answered wrong, whatever the total score. |
| Standardized exam | An exam with fixed, official rules, such as the driving-theory test. |
| MoSCoW | A way to rank priority: Must have, Should have, Could have, Won't have (this time). |
