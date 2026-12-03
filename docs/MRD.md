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

The proposed interview sample is 5 staff members (ASSUMED).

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