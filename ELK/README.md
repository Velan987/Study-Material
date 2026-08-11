# Local ELK Stack

This is a minimal local Elastic Stack setup for testing:

- Elasticsearch on `http://localhost:9200`
- Kibana on `http://localhost:5601`
- Logstash reading `sample-logs/app.log`
- Logstash HTTP input on `http://localhost:8080`

Security is disabled because this is meant for local development only.

## Start

```bash
cd /Users/velak/Documents/Codex/2026-07-10/can/outputs/elk-local
docker compose up -d
```

Follow Logstash logs:

```bash
docker compose logs -f logstash
```

Check Elasticsearch:

```bash
curl http://localhost:9200
curl "http://localhost:9200/_cat/indices?v"
```

## Send A Test Event

Append a log line to the mounted file:

```bash
echo '{"timestamp":"2026-07-10T10:40:00Z","service":"auth-api","level":"ERROR","status_code":401,"duration_ms":44,"message":"Invalid login attempt"}' >> sample-logs/app.log
```

Or send JSON directly to Logstash over HTTP:

```bash
curl -X POST http://localhost:8080 \
  -H 'Content-Type: application/json' \
  -d '{"timestamp":"2026-07-10T10:41:00Z","service":"orders-api","level":"INFO","status_code":201,"duration_ms":122,"message":"Order created"}'
```

## Kibana Setup

Open:

```text
http://localhost:5601
```

Then create a data view:

```text
Stack Management -> Data Views -> Create data view
```

Use:

```text
Name: local-app-logs-*
Timestamp field: @timestamp
```

Go to Discover and try KQL searches:

```text
level: "ERROR"
```

```text
service: "payment-api" and status_code >= 500
```

## Stop

```bash
docker compose down
```

Remove Elasticsearch data too:

```bash
docker compose down -v
```
