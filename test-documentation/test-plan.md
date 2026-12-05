# Test Plan – ParcelFlow

## Objective
Validate shipment creation and tracking across API, database and Android UI.

## Features under test
- Health endpoint
- Create shipment
- Retrieve shipment by tracking code
- Invalid payload handling
- Unknown tracking code handling

## Approach
Run backend tests first, API collection second, then Android smoke and exploratory testing. Run regression after changes to shipment creation or tracking.

## Test data
Use synthetic recipient names and destinations. Do not use real customer data.

## Deliverables
Test cases, execution evidence, defect reports, API collection, automation report and release summary.

## Risks
Unstable emulator, unavailable database, environment configuration drift and incomplete mobile screens.

## Schedule
To be populated with actual project dates and execution estimates.
