from fastapi import FastAPI
from fastapi.responses import JSONResponse
from api.routes import router

app = FastAPI(
    title="Employee Management API",
    description="REST API for managing employees — add, remove, promote, and list.",
    version="1.0.0",
)

app.include_router(router)


@app.get("/", tags=["Health"])
def root():
    return {"message": "Employee Management API is running", "docs": "/docs"}


@app.exception_handler(Exception)
async def generic_exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={"success": False, "message": str(exc)},
    )
