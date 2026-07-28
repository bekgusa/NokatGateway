import time

from fastapi import FastAPI, Request

from app.contracts.request import ChatRequest
from app.contracts.response import ChatResponse
from app.router.router import Router


app = FastAPI(
    title="Nokat AI Gateway",
    version="0.1.0",
)

router = Router()


@app.middleware("http")
async def log_requests(
    request: Request,
    call_next,
):
    started = time.perf_counter()

    response = await call_next(request)

    elapsed = (
        time.perf_counter() - started
    ) * 1000

    print(
        f"[Gateway] {request.method} "
        f"{request.url.path} "
        f"{response.status_code} "
        f"{elapsed:.2f} ms"
    )

    return response


@app.get("/")
def root():
    return {
        "service": "Nokat AI Gateway",
        "status": "online",
    }


@app.post("/v1/chat")
def chat(
    request: ChatRequest,
) -> ChatResponse:
    return router.chat(request)