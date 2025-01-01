# GCP Cloud Skills Tracker

This repository is my personal Spring Boot project for learning and demonstrating cloud-native backend development on Google Cloud Platform. I built the core version in 2025 and refreshed it in 2026 for my own portfolio and deployment workflow.

It includes a small REST API for managing users, skills, achievements, and profiles, with PostgreSQL persistence and JWT-based authentication.

## What this project contains

- Spring Boot backend with REST endpoints
- PostgreSQL database integration
- JWT authentication and role-based access
- Flyway database migrations
- Docker and Terraform setup for GCP deployment

## Run locally

1. Start PostgreSQL with Docker:

```bash
docker-compose up
```

2. Run the application with the development profile:

```bash
./mvnw clean test
./mvnw spring-boot:run -Dspring-boot.run.profiles=dev
```

3. Login to get a token:

```bash
curl -X POST http://localhost:8080/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"password"}'
```

## Deploy to GCP

The deployment files in the deploy folder are set up for a basic Google Cloud deployment workflow using Terraform and Docker.

Example flow:

```bash
cd deploy
terraform init
terraform apply
```

Then build and deploy the container image to Cloud Run or Container Registry as needed.

## Notes

This project is now maintained as my own portfolio repository and has been personalized for my cloud learning journey.

## License

This project is available for personal learning and portfolio use.
