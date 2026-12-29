# Golden Path Python Service Template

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
minimal demonstration service. Production applications
should adopt an appropriate production-grade server
and dependency management strategy.

## Shared Helm chart

The root-level values.yaml provides deployment defaults
for the shared service chart maintained in:

https://github.com/team-charlie-coderco1/golden-path-gitops

Chart location: charts/service.

The template does not maintain a separate Helm chart.

### Service naming

The shared chart derives the service name from the Helm
release name rather than a separate name value.

The intended ApplicationSet integration derives the
release name from services/<name>/ in GitOps.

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

## Validation evidence

### Application and container

- Four automated application tests passed.
- Multi-stage Docker build completed successfully.
- All three application endpoints returned HTTP 200.
- Runtime UID and GID verified as 65532.
- Read-only root filesystem verified.
- All Linux capabilities dropped.
- No new privileges enabled.
- CPU limit of 200m and memory limit of 128Mi verified.
- Container readiness polling passed on the first attempt.

### Shared chart

Validation performed against:

- Chart: service
- Chart version: 0.1.0
- Helm version: v4.3.3
- GitOps revision: e91d56c7fb1b9da6662b82a4b1c0d3c183a155bd

Strict Helm lint passed.

ServiceAccount, Service, Deployment and Ingress
manifests rendered successfully.

Service naming, selectors, ports, health probes,
resource limits and security configuration were reviewed.

Synthetic ownership and image metadata were used
exclusively for local rendering and must not be deployed.

## Continuous integration

The template uses the central Golden Path reusable workflow:

- Repository: team-charlie-coderco1/golden-path
- Workflow: .github/workflows/build-and-push.yml
- Pinned revision: b17e3f7bf5e91a6637c4a3ade1f6b317db6935f4

The workflow runs on pull requests and pushes to main.

The central workflow builds the container image without
publishing images from the template repository itself.

Template publishing safeguards were introduced in
Golden Path PR #74.

Generated service repositories need no repository variables.
The build takes its names from the repository's own name:

- ECR repository: linkly-svc-<repository name>
- Publishing IAM role: linkly-svc-<repository name>-publish

The front door opens a Terraform pull request for both. Until it is
merged and applied, a push to main fails at the AWS login.

AWS authentication uses GitHub Actions OIDC rather than
long-lived AWS access keys.

The reusable workflow is pinned to a full commit SHA
for immutable version referencing.

### CI validation

- Reusable workflow caller validated with actionlint v1.7.12.
- All four Python template publishing safeguards verified
  at the pinned central workflow revision.
- Git whitespace validation passed.

## Integration status

Central reusable workflow integration has been verified
through GitHub Actions.

Main branch CI validation:

- Workflow run: 51852617014
- Build Container Image: successful.
- Publish Image to ECR: skipped as expected.
- Update Development Image Digest: skipped as expected.

Evidence:
https://github.com/team-charlie-coderco1/golden-path-python-template/actions/runs/51852617014

GitHub template repository configuration has been enabled
and verified with isTemplate=true.

To create a new Python service repository, select
"Use this template" on the GitHub repository page.

Live AWS publishing, Kubernetes deployment, Argo CD
reconciliation, Pod Identity, ingress, DNS and production
load capacity have not yet been verified.
