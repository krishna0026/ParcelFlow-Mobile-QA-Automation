# ParcelFlow – Test Strategy

## 1. Objective
Assess functional correctness, reliability, usability and compatibility of the fictional ParcelFlow parcel-delivery application and its backend.

## 2. Scope
In scope: registration/login (planned), shipment creation, tracking, pickup workflow (planned), API validation, database consistency, Android UI and performance smoke testing.
Out of scope: real carrier integrations, payment processing, production security certification and actual parcel operations.

## 3. Test levels
- Unit: backend service and validation logic.
- API/component: REST contract, status codes, schema and authorization (authorization to be added).
- Integration: API-to-database persistence and state consistency.
- UI/system: Android end-to-end user journeys.
- Non-functional: basic performance, compatibility, usability and resilience.

## 4. Test types
Functional, regression, smoke, exploratory, negative, boundary-value, compatibility and performance testing.

## 5. Risk-based priorities
P0: shipment creation/tracking data integrity and pickup authorization.
P1: authentication, cancellation and locker availability.
P2: history presentation and non-critical UI details.

## 6. Entry criteria
Deployable build available; test environment healthy; requirements reviewed; test data prepared.

## 7. Exit criteria
No open critical defects; planned critical regression tests pass; known risks documented; release evidence reviewed. Thresholds must be agreed with product stakeholders.

## 8. Environments and data
Local Docker backend, dedicated test database, Android emulator and later physical/cloud devices. Use synthetic personal data only.

## 9. Defect management
Record summary, environment, build, preconditions, steps, actual/expected results, severity, priority, evidence and reproducibility.

## 10. Reporting
Report execution totals, pass/fail/blocked, defect severity, automation stability, coverage gaps and release risks.
