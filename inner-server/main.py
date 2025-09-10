from fastapi import FastAPI, Request
import uvicorn
from cloudevents.http import from_http
import logging
import sys

# Configure logging
logger = logging.getLogger("cloudevents_api")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
logger.addHandler(handler)

app = FastAPI(title="Hello API", description="A simple API that returns hello and handles CloudEvents")

@app.get("/inner")
async def root():
    return {"message": "hello"}

@app.post("/event")
async def receive_cloudevent(request: Request):
    headers = {k: v for k, v in request.headers.items()}  # 保证 str->str
    body = await request.body()  # bytes
    event = from_http(headers, body)
    logger.info(f"Received event: {event}")
    
    # Return acknowledgment
    return {"status": "received", "event_id": event["id"] if "id" in event else "unknown"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)