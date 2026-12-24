from __future__ import annotations

import uuid
from typing import Dict

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel

try:
    # Prefer importing from parent package path if available
    from ..bulls_and_cows.game import generate_secret, count_bulls_and_cows, is_valid_guess  # type: ignore
    from ..bulls_and_cows.progress import progress_score  # type: ignore
except Exception:  # pragma: no cover - fallback to local copies
    # Fallback to local copies if running as a standalone app
    from game import generate_secret, count_bulls_and_cows, is_valid_guess  # type: ignore
    from progress import progress_score  # type: ignore


MAX_ATTEMPTS_DEFAULT = 10
SECRET_LENGTH_DEFAULT = 4


class NewGameResponse(BaseModel):
    game_id: str
    length: int
    max_attempts: int


class GuessRequest(BaseModel):
    game_id: str
    guess: str


class GuessResponse(BaseModel):
    bulls: int
    cows: int
    progress: int
    attempts_left: int
    status: str  # "playing" | "won" | "lost"
    secret: str | None = None


app = FastAPI(title="Bulls and Cows API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class GameState(BaseModel):
    secret: str
    attempts_left: int
    length: int
    finished: bool = False
    final_status: str | None = None  # "won" | "lost" | None


# In-memory game storage. For demo purposes only.
GAMES: Dict[str, GameState] = {}


@app.post("/api/new-game", response_model=NewGameResponse)
def new_game() -> NewGameResponse:
    secret = generate_secret(SECRET_LENGTH_DEFAULT)
    game_id = str(uuid.uuid4())
    GAMES[game_id] = GameState(secret=secret, attempts_left=MAX_ATTEMPTS_DEFAULT, length=SECRET_LENGTH_DEFAULT)
    return NewGameResponse(game_id=game_id, length=SECRET_LENGTH_DEFAULT, max_attempts=MAX_ATTEMPTS_DEFAULT)


@app.post("/api/guess", response_model=GuessResponse, response_model_exclude_none=True)
def make_guess(payload: GuessRequest) -> GuessResponse:
    game = GAMES.get(payload.game_id)
    if not game:
        raise HTTPException(status_code=404, detail="game_not_found")

    # Reject if already finished; surface the secret and do not change state
    if game.finished:
        return GuessResponse(
            bulls=0,
            cows=0,
            progress=0,
            attempts_left=0,
            status=game.final_status or "lost",
            secret=game.secret,
        )

    # Safety: if attempts are depleted, mark finished and return
    if game.attempts_left <= 0:
        game.finished = True
        game.final_status = "lost"
        return GuessResponse(bulls=0, cows=0, progress=0, attempts_left=0, status=game.final_status, secret=game.secret)

    if not is_valid_guess(payload.guess, game.length):
        # Return the exact shape requested (top-level keys, not nested under detail)
        raise HTTPException(
            status_code=400,
            detail="invalid_guess",
        )

    bulls, cows = count_bulls_and_cows(game.secret, payload.guess)
    prog = progress_score(bulls, cows, game.length)

    # Consume attempt unless already won on this move
    won_now = bulls == game.length
    if not won_now:
        game.attempts_left -= 1

    status: str
    secret_out: str | None = None

    if won_now:
        status = "won"
        secret_out = game.secret
        game.attempts_left = max(game.attempts_left, 0)
        game.finished = True
        game.final_status = "won"
    elif game.attempts_left <= 0:
        status = "lost"
        secret_out = game.secret
        game.finished = True
        game.final_status = "lost"
    else:
        status = "playing"

    # If the game ended, keep it in memory but include secret
    return GuessResponse(
        bulls=bulls,
        cows=cows,
        progress=prog,
        attempts_left=game.attempts_left,
        status=status,
        secret=secret_out,
    )


# Override default handler for invalid_guess to include message at top-level
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc: HTTPException):  # type: ignore[no-redef]
    # If our explicit "invalid_guess" sentinel is used, enrich with message and top-level shape
    if exc.status_code == 400 and exc.detail == "invalid_guess":
        return JSONResponse(status_code=400, content={"detail": "invalid_guess", "message": "Нужно 4 уникальные цифры"})
    # Fallback to FastAPI default semantics
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})


# For local run: uvicorn main:app --reload --port 8000
