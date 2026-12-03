# Market Requirements Document: PolicyDesk

## 1. Problem

Employees often face difficulties finding simple company rules in long policy documents. They spend time searching through multiple files or contacting HR and IT support.

This creates delays and repeated questions. Different employees may also receive different answers.

Status: ASSUMPTION – Needs validation through staff interviews.

## 2. Users

| User | Need | Current Problem |
|---|---|---|
| Employee | Correct answers with document references | Searches multiple files |
| Support Agent | Fewer repeated questions and properly routed tickets | Answers the same questions daily |
| Administrator | Access control, cost monitoring and audit records | Limited visibility into user activities |

Status: ASSUMPTION – User needs have not yet been validated.

## 3. Alternatives

| Option | Advantages | Disadvantages |
|---|---|---|
| Do Nothing | No additional cost | Time loss continues |
| Better Folder Search or FAQ | Cheap and predictable | Users still need to read documents |
| Ready-made Product | Quick to start | Pricing, data location and vendor lock-in |
| Build PolicyDesk | Custom access rules and system control | Development and maintenance costs |

Status: ASSUMPTION – Requires further validation.

## 4. Product Intent

PolicyDesk aims to help employees find answers from company documents they are allowed to access.

The application should:
- Provide answers with document citations.
- Respect document access permissions.
- Allow users to raise support tickets when answers are unavailable.
- Help administrators monitor system activities.

Status: ASSUMPTION – Proposed product intent.

## 5. Success Measures

The following are proposed pilot targets, not actual measured results.

| Metric | Target | Status |
|---|---|---|
| Correct answers with citations | 60% | ASSUMED |
| Reduction in repeated helpdesk questions after one month | 30% | ASSUMED |
| Unauthorized document disclosures | Zero | ASSUMED |

## 6. Stop Conditions

The project should be reviewed or stopped if:

- Fewer than 40% of answers contain correct citations after two rounds of improvements. (ASSUMED)
- An access leak occurs and cannot be fixed and tested.
- Monthly operating costs exceed the value of time saved.

## 7. Interview Findings

No staff interviews have been completed yet. The following are assumptions, not verified findings.

| Interview Question | Initial Assumption |
|---|---|
| How do employees find company rules? | They search files or contact HR. |
| How long does it take? | It may take several minutes. |
| Why might employees distrust automatic answers? | Incorrect answers or missing references may reduce trust. |

## 8. Interview Plan

The proposed interview sample is 5 staff members (ASSUMED - NOT YET VALIDATED).

The interviews will investigate:
- Current methods of finding company rules.
- Time spent searching for information.
- Trust in automatic answers.
- Reasons for contacting HR or IT.

## 9. Risks

- Incorrect answers may reduce employee trust.
- Sensitive documents may be exposed if access control fails.
- Poor document quality may affect answer accuracy.
- Operating costs may become too high.
- Employees may prefer existing search methods.

Status: ASSUMPTION – Initial product risks.

## 10. Conclusion

PolicyDesk aims to make company policy information easier to access through accurate answers with document citations.

The project should be evaluated through staff interviews and a pilot. It should continue only if it provides useful answers, protects document access and saves employees' time.

Note: This document contains initial assumptions. Actual interview findings and measured results must be added when available.




## Stakeholder Interview Validation

### Interview Status

Status: ASSUMPTION - NOT YET VALIDATED

The following responses are illustrative stakeholder assumptions.
They are not actual interview findings.

### Sample Stakeholder Responses

**Staff 1:** Finding the correct and latest policy document takes time.

**Staff 2:** Policy documents are stored in different folders, making information difficult to locate.

**Staff 3:** Understanding complex policy documents sometimes requires help from other team members.

**Staff 4:** Identifying important policy updates is difficult.

**Staff 5:** Having answers with references to the original policy document would make work easier.

### Validation Plan

- Interview five actual staff members.
- Record their responses without changing their meaning.
- Identify repeated problems.
- Compare actual findings with the assumptions above.
- Update this MRD based on verified findings.

### Current Conclusion

PolicyDesk may help users find policy information
and understand documents more efficiently.

This conclusion remains an assumption until validated
through actual stakeholder feedback.







## MRD Clarity Review

### Review Type
AI-assisted sample review - not an independent team review.

### Review Questions and Expected Understanding

**1. Who are the target users?**

Employees who need to find and understand company policies.
HR and IT support teams may also benefit from the platform.

**2. What does success mean?**

Providing accurate policy answers with references to original documents and reducing repeated support questions.

**3. When should development be stopped or reconsidered?**

If the system repeatedly provides incorrect answers, fails to provide reliable citations, exposes unauthorized information, or does not solve actual user problems.

### Review Feedback

The product intent, target users and stop conditions are understandable.
Success metrics still require validation using actual user feedback and testing.

### Validation Status

AI-assisted review completed.
Independent team review: Pending.





## Break It on Purpose – Failure Analysis

The following analysis identifies five possible reasons why PolicyDesk may fail and proposes low-cost tests to validate each risk.

### 1. Incorrect AI-generated Answers

**Failure Risk:** The AI assistant may provide incorrect or misleading answers about company policies.

**Cheap Test:** Prepare 10 sample policy-related questions. Compare the generated answers with the original policy documents and verify their accuracy.

**Status:** ASSUMED – NOT YET TESTED.

### 2. Outdated Policy Information

**Failure Risk:** The system may provide information from outdated policy documents instead of the latest approved version.

**Cheap Test:** Upload old and updated versions of a sample policy document. Ask questions about the policy and verify whether the system uses the correct version.

**Status:** ASSUMED – NOT YET TESTED.

### 3. Poor User Experience

**Failure Risk:** Employees may find the application difficult to understand or use.

**Cheap Test:** Ask 5 sample users to try the application and collect feedback about navigation, document search and answer clarity.

**Status:** ASSUMED – NOT YET TESTED.

### 4. Ineffective Document Search

**Failure Risk:** The application may fail to identify relevant information from uploaded policy documents.

**Cheap Test:** Upload 10 sample policy documents and test different search queries. Check whether the correct documents and relevant information are returned.

**Status:** ASSUMED – NOT YET TESTED.

### 5. Security and Unauthorized Access

**Failure Risk:** Unauthorized users may access confidential company documents or information.

**Cheap Test:** Create different user accounts with different access permissions. Verify that each account can access only the documents it is authorized to view.

**Status:** ASSUMED – NOT YET TESTED.

### Overall Failure Analysis Conclusion

PolicyDesk has potential risks related to answer accuracy, document freshness, usability, search effectiveness and information security.

The proposed tests provide low-cost ways to identify these risks before expanding the product.

Actual test results must be recorded before considering these risks validated.