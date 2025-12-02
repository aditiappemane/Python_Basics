from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi import HTTPException
from fastapi import status
from fastapi.exceptions import RequestValidationError

class ItemNotFound(Exception):
    def __init__(self, item_id: int):
        self.item_id = item_id

async def item_not_found_handler(request: Request, exc: ItemNotFound):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"error": "ItemNotFound", "message": f"Item with id {exc.item_id} not found"},
    )

async def validation_exception_handler(request: Request, exc: RequestValidationError):
    # Return a concise custom JSON response when body validation fails
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"error": "ValidationError", "details": exc.errors()},
    )
