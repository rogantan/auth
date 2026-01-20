from fastapi import FastAPI, Depends, HTTPException, Request
from app.settings import settings
from starlette.middleware.cors import CORSMiddleware
from sqlalchemy.exc import IntegrityError


app = FastAPI(
    title=settings.PROJECT_TITLE,
    version="1.0.0",
    root_path=settings.FAST_API_PREFIX
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.add_exception_handler(IntegrityError)
async def integrity_handler_error(request: Request, exc: IntegrityError):
    raise HTTPException(status_code=400, detail=str(exc.orig).split("\nDETAIL:  ")[1])


@app.get("/users/me")
async def read_users_me(current_user):
    return current_user