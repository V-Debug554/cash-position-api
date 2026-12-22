
# Cash Position API

A containerised treasury intelligence REST API providing consolidated visibility of simulated cash balances across African banking subsidiaries.

## Project Overview

Inspired by Soko Awe's treasury intelligence use case, this project demonstrates automated testing, containerisation and cloud deployment.

## Technologies Used

- Python and Flask
- Gunicorn
- Pytest
- Docker
- Git and GitHub
- GitHub Actions
- AWS EC2
- Ubuntu Linux
- SSH

## Architecture

```mermaid
flowchart TD
    A[Local Development - VS Code] --> B[GitHub Repository]
    B --> C[GitHub Actions]
    C --> D[Automated Tests]
    B -->|Manual deployment| E[AWS EC2 - Ubuntu]
    E --> F[Docker Container]
    F --> G[Gunicorn and Flask API]
    H[Browser] -->|SSH Tunnel| E
```

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| /health | GET | Application health check |
| /positions | GET | Consolidated cash positions |

## Simulated Cash Positions

| Subsidiary | Balance USD |
|---|---:|
| Nairobi | 50,000 |
| Kigali | 30,000 |
| Kampala | 20,000 |
| Total | 100,000 |

## Run Locally

```bash
docker build -t cash-position-api .
docker run --rm -p 127.0.0.1:8000:8000 cash-position-api
```

## Automated Testing

```bash
pip install -r requirements-dev.txt
python -m pytest
```

GitHub Actions automatically runs tests on pushes and pull requests targeting the main branch.

## AWS Deployment

- Provisioned an Ubuntu EC2 instance.
- Configured encrypted EBS storage.
- Restricted SSH access to a specific IPv4 address.
- Verified the SSH host fingerprint.
- Installed Docker and Git on the server.
- Cloned the GitHub repository.
- Built and deployed the Docker container.
- Verified API endpoints using curl.
- Accessed the API through SSH port forwarding.
- Terminated the instance after successful verification to control cloud costs.

## Project Status

Successfully deployed and tested on AWS EC2.

Continuous integration is automated, while cloud deployment is currently manual.

This project uses simulated financial data and is not a production banking system.

## Author

Victoria Gicheru

AWS Certified Cloud Practitioner

Aspiring Cloud and DevOps Engineer
