# FastAPI Webhook → Slack Alert

This project exposes a local FastAPI webhook endpoint. When it receives a payload with `status="completed"`, it sends a formatted message to a Slack channel using Slack’s `chat.postMessage` API.

## What’s in the repo

- `main.py`: FastAPI app with `POST /webhook`
- `slack_alert.py`: Slack message builder + sender
- `requirements.txt`: pinned dependencies


## Prerequisites

- Python (recommended: use the included `env/` virtualenv)
- A Slack workspace where you can install an app
- `ngrok` (to expose your local webhook publicly for testing)

## Setup

### 1) Install dependencies

If you want to use the repo’s existing venv:

```bash
env/bin/python -m pip install -r requirements.txt
```

If you want to create a fresh venv instead:

```bash
python3 -m venv env
env/bin/python -m pip install -r requirements.txt
```



## Run locally

Start the API:

```bash
env/bin/uvicorn main:api --reload --host 127.0.0.1 --port 8000
```

Endpoints:
- `GET /` health check
- `POST /webhook` webhook receiver

## Expose localhost with ngrok (for testing)

In another terminal:

```bash
ngrok http 8000
```


## Test the webhook

### Using curl

Send a “completed” payload:

```bash
curl -X POST "http://127.0.0.1:8000/webhook" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "completed",
    "id": "123",
    "agent_id": "agent_abc",
    "conversation_duration": 42,
    "transcript": "Hello from webhook"
  }'
```

Expected:
- HTTP 200 response
- A Slack message posted to your configured channel

If `status` is not `completed`, the API returns HTTP 200 and does nothing:

```bash
curl -X POST "http://127.0.0.1:8000/webhook" \
  -H "Content-Type: application/json" \
  -d '{"status":"processing"}'
```

## Typical webhook provider testing flow (local only)

Because this project is not hosted, the common setup is:

1. Run FastAPI locally on `http://127.0.0.1:8000`
2. Run `ngrok http 8000`
3. Copy ngrok’s **public** URL + `/webhook`
4. Paste it into your webhook provider’s webhook URL field
5. Trigger a test event from the provider




