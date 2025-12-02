from fastapi import FastAPI, Depends
from fastapi.responses import JSONResponse
from fastapi import status
from routers import items as items_router
from exceptions import ItemNotFound, item_not_found_handler, validation_exception_handler
from fastapi.exceptions import RequestValidationError
from dependencies import request_logger

app = FastAPI(title="FastAPI Assignment")

# root endpoint
@app.get("/", summary="Root endpoint")
def root():
    return {"message": "Hello FastAPI"}

app.include_router(items_router.router)

app.add_exception_handler(ItemNotFound, item_not_found_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
