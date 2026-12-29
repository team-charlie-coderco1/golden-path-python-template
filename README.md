# service-template-python

A lightweight Python web service starter for the Team Charlie
Golden Path internal developer platform.

## Features

- Python 3.12 standard-library HTTP server
- No external Python dependencies
- Configurable application port (default: 8080)
- Liveness and readiness endpoints
- Automated application tests
- Multi-stage Docker build
- Non-root execution (UID/GID 65532)

## Local development

Prerequisites: Python 3.12 and Docker.

Run the application:

    python3 app.py

Run application tests:

    python3 -B -m unittest -v

## Build and run with Docker

    docker build -t service-template-python:local .

    docker run --rm -p 127.0.0.1:8080:8080 \
      service-template-python:local

## Endpoints

| Endpoint | Purpose |
|----------|---------|
| / | Starter application response |
| /healthz | Liveness check |
| /readyz | Readiness check |

Verify the endpoints:

    curl --fail http://localhost:8080/
    curl --fail http://localhost:8080/healthz
    curl --fail http://localhost:8080/readyz

## Configuration

The PORT environment variable overrides the default port
of 8080. Container and deployment port configuration must
match the application port.

## Health checks

The starter application has no external dependencies.
Both health endpoints return HTTP 200 while the server
is responding.

Services with external dependencies should extend their
readiness checks as appropriate.

Liveness checks should not fail solely because an external
dependency is temporarily unavailable.

## Application server

The standard-library HTTP server is intended for this
minimal starter service. Production applications
should adopt an appropriate production-grade server
and dependency management strategy.

## Shared Helm chart

The root-level values.yaml provides deployment defaults
for the shared service chart maintained in:

https://github.com/team-charlie-coderco1/golden-path-gitops

Chart location: charts/service.

This repository does not maintain a separate Helm chart.

### Service naming

The shared chart derives the service name from the Helm
release name rather than a separate name value.

The release name comes from services/<name>/ in GitOps.

### Deployment defaults

| Configuration | Default |
|---------------|---------|
| Application port | 8080 |
| Liveness path | /healthz |
| Readiness path | /readyz |
| CPU request | 50m |
| Memory request | 64Mi |
| CPU limit | 200m |
| Memory limit | 128Mi |

These resource settings are initial defaults, not
production capacity recommendations.

### Required service configuration

Populate the following values before deployment:

- team
- owner
- image.repository
- image.tag
- image.digest

The shared chart deploys images using the repository
and immutable digest. The tag provides version traceability.

Required service-specific values are intentionally empty.

## Continuous integration

Builds use the central Golden Path reusable workflow:

- Repository: team-charlie-coderco1/golden-path
- Workflow: .github/workflows/build-and-push.yml

It runs on pull requests and on pushes to main. Images are
published only from main.

The workflow reference is pinned in .github/workflows/build.yml.

This repository needs no repository variables.
The build takes its names from the repository's own name:

- ECR repository: linkly-svc-<repository name>
- Publishing IAM role: linkly-svc-<repository name>-publish

The front door opens a Terraform pull request for both. Until it is
merged and applied, a push to main fails at the AWS login.

AWS authentication uses GitHub Actions OIDC rather than
long-lived AWS access keys.