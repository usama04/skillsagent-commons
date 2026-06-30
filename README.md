# commons

Shared API contracts for SkillsAgent microservices.

## Response envelope

All services use the canonical envelope:

```json
{
  "code": 200,
  "message": "Success",
  "data": {}
}
```

Errors use the same shape with non-2xx `code` values and optional structured details in `data`.
