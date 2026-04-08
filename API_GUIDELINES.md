# API Guidelines

## The Job Protocol
All communication between the Core Kernel and the Agent Swarm occurs via JSON payloads in the `jobs/pending` directory.

### Job Request Schema
```json
{
  "job_id": "12345",
  "type": "research",
  "domain": "aero-space",
  "payload": {
    "topic": "plasma deflection"
  }
}
```

### Response Schema
Agents must write a JSON file to `jobs/completed/` with the same `job_id`:
```json
{
  "job_id": "12345",
  "status": "success",
  "data": { ... }
}
```
If an error occurs, agents must drop the file into `jobs/failed/` with an `error` string.
