# ParcelFlow – Mobile QA Automation Project

## About the project

I started this project to improve my practical knowledge of software testing and automation, especially mobile application testing.

The idea is to build a simple parcel delivery application and use it as a base for testing different features. For example, a user should be able to create a shipment, check its status, view delivery history and find pickup information.

My main focus is not just developing the application. I want to understand how QA works throughout the development process, from writing test cases to automating tests and running them through a CI/CD pipeline.

I'm building this project step by step and documenting what I learn along the way.

## What I'm working on

- Manual testing: writing test scenarios, test cases and performing exploratory testing.
- API testing: checking API requests, responses, status codes and negative scenarios.
- Mobile automation: using WebdriverIO, Appium and TypeScript to automate mobile test scenarios.
- Backend testing: testing application APIs built with Python and FastAPI.
- Database testing: using SQL to verify stored data.
- CI/CD: setting up GitLab CI to run tests automatically.
- Performance testing: using k6 to check basic API performance.
- Test documentation: maintaining test plans, bug reports and release checklists.

## Technologies

| Area | Tools |
|---|---|
| Mobile application | React Native |
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| Mobile automation | Appium, WebdriverIO, TypeScript |
| API testing | Postman, Newman |
| Performance testing | k6 |
| CI/CD | GitLab CI |
| Containers | Docker, Docker Compose |
| Version control | Git, GitHub |
| Test management | Jira, Xray |

## Project structure

```text
ParcelFlow-Mobile-QA-Automation/
│
├── mobile-app/          # Mobile application
├── backend/             # Backend APIs
├── automation/          # Mobile automation tests
├── api-testing/         # API test collection
├── performance/         # Performance test scripts
├── database/            # SQL queries and database checks
├── test-documentation/  # Test cases, test plan and QA documents
│
├── docker-compose.yml
├── .gitlab-ci.yml
├── .env.example
├── .gitignore
└── README.md
```

## Running the backend

I'm using Docker Compose to run the backend and database locally.

First, make sure Docker is installed and running.

Clone the repository:

```bash
git clone git@github.com:krishna0026/ParcelFlow-Mobile-QA-Automation.git
cd ParcelFlow-Mobile-QA-Automation
```

Start the services:

```bash
docker compose up --build
```

To stop the services:

```bash
docker compose down
```

## My goal

I want to make this a practical QA project rather than just another repository with test scripts.

By the end, I want to be comfortable with designing test scenarios, finding and reporting defects, testing APIs, automating mobile applications, checking database records and integrating tests into a CI/CD pipeline.

I'll keep improving the project as I learn and add more test scenarios and automation coverage.
