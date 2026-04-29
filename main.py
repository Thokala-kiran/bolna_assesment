from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from slack_alert import send_slack_alert
api = FastAPI()


@api.get("/")
def read_root():
    return {"message": "Main API"}

@api.post("/webhook")
async def webhook(request: Request):
    try:
        data = await request.json()
            
    except Exception as e:
        print(f"Error occurred: {e}")
        return JSONResponse(content={"message": "Error occurred while processing webhook"}, status_code=400)
    

    if data.get('status') == 'completed':
        id = data.get('id')
        agent_id = data.get('agent_id')
        duration = str(data.get("conversation_duration")) + 's'
        transcript = data.get("transcript")
    else :
        return JSONResponse(content={"message": "Webhook received but status is not completed"}, status_code=200)
    
    message = {
        "ID": id,
        "Agent ID": agent_id,
        "Duration": duration,
        "Transcript": transcript
    }
    try:
        response = send_slack_alert(message)
        if response is not None and response.status_code == 200:
            return JSONResponse(content={"message": "Webhook received and Slack alert sent successfully"}, status_code=200)
        else:
            if response is not None:
                print(f"Failed to send Slack alert: {response.text}")
            return JSONResponse(content={"message": "Webhook received but failed to send Slack alert"}, status_code=500)
    except Exception as e:
        print(f"Error occurred while sending Slack alert: {e}")
        return JSONResponse(content={"message": "Webhook received but error occurred while sending Slack alert"}, status_code=500)
