from fastapi import FastAPI, Request, HTTPException
from app.limiter.token_bucket import TokenBucket

app = FastAPI()

limiter = TokenBucket(capacity=10, refill_rate=1)


@app.get("/")
async def home(request: Request):
    client_ip = request.client.host

    allowed = await limiter.allow_request(client_ip)

    if not allowed:
        raise HTTPException(status_code=429, detail="Too Many Requests")

    return {"message": "Request successful"}
