# ParcelFlow – Mobile QA Automation Platform

A portfolio project for demonstrating end-to-end QA ownership for a fictional parcel-delivery application. It is inspired by common logistics workflows, not Packeta's proprietary software.

## What is included
- FastAPI backend with parcel creation and tracking endpoints
- PostgreSQL Docker Compose configuration
- React Native starter application
- WebdriverIO + Appium TypeScript automation scaffold
- Postman collection for API checks
- k6 performance smoke test
- GitLab CI pipeline starter
- QA strategy, test plan, test cases, bug report and release templates

> This is a runnable starter scaffold, not a finished production application. Complete the TODOs, install dependencies, configure secrets/runners and execute tests before claiming results on your CV.

## Quick start – backend
```bash
cp .env.example .env
docker compose up --build
```
API docs: http://localhost:8000/docs

## Run backend tests locally
```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -q
```

## API smoke test
Import `api-testing/collections/ParcelFlow.postman_collection.json` into Postman. Set `baseUrl` to `http://localhost:8000`.

## Mobile automation
Install Node.js, Java, Android Studio and Appium 2 with UiAutomator2. Build/install the React Native app on an Android emulator, then configure `automation/.env` and run:
```bash
cd automation
npm install
npx wdio run wdio.conf.ts
```
The sample UI spec is a framework starter; adapt selectors to the app build and verify them on a device.

## Performance smoke test
```bash
k6 run performance/k6/tracking-smoke.js
```

## Repository roadmap
1. Complete application screens and API workflows.
2. Add authentication, validation, database migrations and negative tests.
3. Expand UI/API regression coverage and device matrix.
4. Configure GitLab runner and secure CI variables.
5. Add test reporting, Jira/Xray traceability and release evidence.
6. Run measured performance tests and document findings.

## Suggested GitHub repository description
End-to-end mobile QA automation portfolio using React Native, FastAPI, PostgreSQL, WebdriverIO, Appium, Postman, GitLab CI and k6.
