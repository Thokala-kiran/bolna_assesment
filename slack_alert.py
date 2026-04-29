import requests
import os


slack_auth = # enter slack bot token
slack_channel =  # enter slack channel id 

def build_slack_message(id, agent_id, duration, transcript):
    duration_text = str(duration) if duration is not None else "N/A"
    transcript_text = transcript if transcript else "N/A"

    blocks = [
        {
            "type": "section",
            "fields": [
                {"type": "mrkdwn", "text": f"*ID:*\n{id}"},
                {"type": "mrkdwn", "text": f"*Agent ID:*\n{agent_id}"},
                {"type": "mrkdwn", "text": f"*Duration:*\n{duration_text}"},
                {"type": "mrkdwn", "text": f"*Transcript:*\n{transcript_text}"}
            ]
        }
    ]
    text = f"Webhook completed: id={id}, agent_id={agent_id}, duration={duration_text}"
    return text, blocks

def send_slack_alert(message):
    if not slack_auth or not slack_channel:
        raise ValueError("Missing Slack config: set SLACK_BOT_TOKEN and SLACK_CHANNEL in environment")

    url = 'https://slack.com/api/chat.postMessage'
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {slack_auth}'
    }
    text, blocks = build_slack_message(message['ID'], message['Agent ID'], message['Duration'], message['Transcript'])
    payload = {
        'channel': slack_channel,
        'text': text,
        'blocks': blocks,
    }
    response = requests.post(url, json=payload, headers=headers)
    if response.status_code != 200:
        print(f"Failed to send Slack alert: {response.text}")
        return response

    try:
        data = response.json()
        if isinstance(data, dict) and data.get("ok") is False:
            print(f"Slack API error: {data}")
    except Exception:
        pass

    return response
    
