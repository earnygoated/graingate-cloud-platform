# GrainGate DynamoDB local practical

## Objective
Persist a validated grain delivery in a DynamoDB table, then read it back by
its partition key.

## Run
From the repository root in Windows PowerShell:

    .\scripts\run-dynamodb-lab.ps1

The runner checks Floci health, installs boto3 only if missing, creates the
table if needed, inserts a sample record, and reads it back.

## Table design
- Table: GrainGateDeliveries
- Partition key: delivery_id (String)
- Billing mode: PAY_PER_REQUEST
- Conditional write: attribute_not_exists(delivery_id)

A conditional insert prevents an accidental overwrite if a delivery ID is
reused. The application generates IDs before persistence.

## What this lab verifies
- DynamoDB table creation through the SDK.
- Item persistence through PutItem.
- Point lookup through GetItem with a consistent read.
- Basic duplicate protection through a condition expression.

## Local-emulator boundary
This exercise targets Floci at http://localhost:4566 using test credentials.
It demonstrates the DynamoDB API workflow, not real AWS billing, IAM security,
multi-AZ durability, backups, encryption key policies, or production capacity.
Those require separate validation; this lab creates no real AWS resources.

The table is intentionally retained between runs. No delete or cleanup command
is included, so the learner can inspect the stored item after the exercise.
