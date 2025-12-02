import time
from fastapi import Request

async def log_request_middleware(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    duration = round((time.time() - start) * 1000, 2)

    # Add custom header
    response.headers["X-Process-Time-ms"] = str(duration)
    print(f"{request.method} {request.url} completed in {duration}ms")

    return response
