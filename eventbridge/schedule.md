# EventBridge Schedule

## Purpose
Automatically starts the AWS Step Functions workflow every 6 hours.

## Configuration

Service:
Amazon EventBridge Schedule

Schedule type:
Recurring

Schedule expression:
rate(6 hours)

Flexible time window:
Off

Target:
AWS Step Functions

State Machine:
yt-data-pipeline

Execution Role:
EventBridgeSchedulerRole

## Workflow

EventBridge Schedule
        ↓
AWS Step Functions
        ↓
YouTube API Lambda
        ↓
Bronze → Silver → Gold Pipeline
