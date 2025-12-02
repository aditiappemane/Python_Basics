from fastapi import FastAPI
from middleware import log_request_middleware
from routers.items import router as items_router

app = FastAPI()

app.middleware("http")(log_request_middleware)

app.include_router(items_router)

@app.get("/")
async def root():
    return {"message": "FastAPI Advanced Setup Working"}
