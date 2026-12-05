# Test Cases – Initial Suite

| ID | Scenario | Steps / Data | Expected result | Priority |
|---|---|---|---|---|
| PF-API-001 | Health check | GET /health | 200 and status=ok | P0 |
| PF-API-002 | Create shipment | Valid recipient and destination | 201; unique tracking code | P0 |
| PF-API-003 | Track existing shipment | Use generated tracking code | 200; matching shipment returned | P0 |
| PF-API-004 | Unknown tracking code | Use non-existent code | 404 | P1 |
| PF-API-005 | Invalid short fields | Recipient=A, destination=X | 422 validation response | P1 |
| PF-UI-001 | Home screen smoke | Launch app | ParcelFlow heading is visible | P1 |
| PF-UI-002 | Tracking guidance | Launch app | Tracking guidance is visible | P1 |

## Additional planned scenarios
Authentication, duplicate registration, invalid credentials, network interruption, retry, expired pickup PIN, invalid pickup PIN, cancellation eligibility, empty history, duplicate requests and concurrent tracking.
