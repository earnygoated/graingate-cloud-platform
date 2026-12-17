# GrainGate Cloud Platform

An independently developed cloud engineering portfolio project for a grain procurement and warehouse operation. The system is being designed and implemented incrementally to explore secure AWS architecture, event-driven workflows, infrastructure automation, and production operations.

> **Project status:** Foundation phase. The repository currently contains project documentation and the initial engineering plan. Application features and AWS deployments will be marked complete only after implementation and verification.

## The operational problem

A grain procurement business receives deliveries from multiple suppliers and collection centres. Each lot needs to be identified, inspected, accepted or rejected, stored, and reconciled with purchasing records. The business needs a dependable way to connect delivery records, quality evidence, inventory movements, and downstream operations.

GrainGate uses this scenario to create a realistic engineering problem with traceable requirements and verifiable outcomes.

## Initial scope

The first release is expected to cover:

- Supplier and collection-centre records.
- Grain delivery and lot registration.
- Quality inspection results and supporting documents.
- Acceptance, rejection, and inventory status transitions.
- Asynchronous processing and operational notifications.
- Auditability, monitoring, and recovery procedures.

The scope will be refined as requirements and architecture decisions are documented.

## Engineering approach

The project follows a build-and-verify workflow:

1. Record the business requirement and acceptance criteria.
2. Document the proposed design and alternatives.
3. Implement the smallest useful vertical slice.
4. Test expected behaviour and failure cases.
5. Record what was verified locally and what requires real AWS.
6. Document operational, security, and cost implications.
7. Commit the implementation and evidence with a meaningful history.

This is not presented as a production deployment for an external customer. It is a hands-on portfolio project; emulator results, local tests, and real AWS validation will be clearly distinguished.

## Proposed AWS services

The target architecture will be selected and revised as requirements become concrete.

| Area | Candidate services | Intended responsibility |
|---|---|---|
| Identity and access | IAM, STS | Workload identity and least-privilege access |
| Object storage | S3 | Inspection documents and evidence |
| Application compute | Lambda, API Gateway | Request handling and business workflows |
| Operational data | DynamoDB | Suppliers, deliveries, lots, and inventory records |
| Messaging | SQS, SNS, EventBridge | Decoupled processing and notifications |
| Observability and audit | CloudWatch, CloudTrail | Logs, metrics, alarms, and API activity history |
| Infrastructure as code | CloudFormation, Terraform | Repeatable infrastructure definitions |

A service is not considered implemented merely because it appears in this proposed design.

## Development environment and constraints

Development begins on a Windows workstation with PowerShell, AWS CLI, Docker, and Floci. The local environment has limited free disk space, so the project prioritises small dependencies, reusable tooling, and incremental setup.

Floci is an AWS emulator, not AWS itself. Each practical exercise will be labelled as one of:

- **LOCAL FULL** — the required behaviour is supported sufficiently for the exercise.
- **LOCAL PARTIAL** — the workflow can be practised, but important AWS behaviour differs or is unavailable.
- **REAL AWS REQUIRED** — genuine AWS is necessary to validate the behaviour.
- **CONCEPT / ALTERNATIVE LAB** — the architecture is studied without claiming emulator equivalence.

No paid AWS resource will be created without first explaining expected charges, cleanup steps, and obtaining approval.

## Repository guide

The repository will grow with the implementation. Planned documentation areas include:

- `docs/architecture/` — system context, component and data-flow diagrams.
- `docs/decisions/` — architecture decision records (ADRs).
- `docs/runbooks/` — deployment, troubleshooting, recovery, and operations.
- `infrastructure/` — infrastructure definitions and service configuration.
- `application/` — application and function code.
- `tests/` — unit and integration tests.
- `evidence/` — selected test results and non-sensitive screenshots.

Directories will be added when there is real content to put in them.

## Current milestone

**Milestone 0 — Engineering foundation**

- [x] Create the public GitHub repository.
- [ ] Verify and preserve the existing local Floci data.
- [ ] Confirm local tool versions and connectivity.
- [ ] Establish the initial architecture and decision records.
- [ ] Create the first tested project slice.

## Security and contribution hygiene

- Never commit cloud credentials, access keys, tokens, private data, or local state files.
- Use least-privilege permissions for AWS identities.
- Keep generated files, virtual environments, caches, and local configuration out of version control.
- Document security assumptions and limitations alongside implementation.
- Prefer small, reviewable commits that explain the engineering change.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
