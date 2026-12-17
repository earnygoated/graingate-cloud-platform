# ADR-001: Separate delivery rules from cloud persistence

- **Status:** Accepted
- **Date:** 2026-12-17

## Context

GrainGate needs consistent delivery validation whether a request arrives through
a local test, an API, or an AWS Lambda function. Tying business rules directly
to an AWS SDK call would make the feature harder to test and blur the boundary
between domain logic and infrastructure.

## Decision

Implement validation and immutable record creation in a Python standard-library
module. Introduce a separate persistence adapter when DynamoDB integration is
built.

The first delivery record contains a generated delivery ID, supplier ID,
collection-centre ID, supported grain type, quantity in kilograms, moisture
percentage, UTC receipt timestamp, and initial status.

## Consequences

- Business validation can be tested without AWS credentials or an emulator.
- String attributes can be mapped consistently to DynamoDB.
- This module does not yet persist records or expose an HTTP endpoint.
- DynamoDB integration and IAM permissions remain explicitly uncompleted work.
