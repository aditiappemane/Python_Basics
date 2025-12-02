from fastapi import Header, HTTPException, Request, Depends
from typing import Optional, Generator
from database import get_db
from sqlalchemy.orm import Session
import time
import logging

logger = logging.getLogger("uvicorn.error")

# Simple request logging dependency
def request_logger(request: Request):
    start = time.time()
    # run endpoint
    try:
        yield
    finally:
        elapsed = (time.time() - start) * 1000
        logger.info(f"{request.method} {request.url.path} completed in {elapsed:.2f}ms")

# Fake auth token dependency
def verify_token(x_token: Optional[str] = Header(None)) -> str:
    """
    Example auth dependency that validates a header X-Token.
    Use in endpoints by adding: token: str = Depends(verify_token)
    """
    if x_token != "secret-token":
        raise HTTPException(status_code=401, detail="Invalid or missing X-Token header")
    return x_token

# Use get_db from database.py (produces generator)
def get_db_session() -> Generator[Session, None, None]:
    yield from get_db()
