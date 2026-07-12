from fastapi import FastAPI, Request
import uvicorn

app = FastAPI(title="Messenger Agent")

@app.post("/reply")
async def reply(request: Request):
    try:
        data = await request.json()
    except:
        data = {}
    message = data.get("message", "")
    sender_id = data.get("sender_id", "")
    
    reply_text = f"Thanks for your message: '{message}'. How can SmallAxe help today?"
    
    print(f"Received from {sender_id}: {message}")
    return {"reply": reply_text}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)