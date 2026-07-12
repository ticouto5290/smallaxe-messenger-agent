@app.post("/reply")
async def reply(request: Request):
    data = await request.json()
    message = data.get("message")
    sender_id = data.get("sender_id")
    
    # Call LM Studio for smart reply
    reply_text = "Thanks for messaging SmallAxe! How can I help with your website or AI needs today?"
    
    # Send back to FB via n8n or directly
    return {"reply": reply_text}