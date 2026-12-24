// Simple API client for FastAPI backend
// Endpoints:
// - POST /api/new-game -> { game_id, length, max_attempts }
// - POST /api/guess    -> { bulls, cows, progress, attempts_left, status, secret? }

const BASE_URL = 'http://localhost:8000'

export type NewGameResponse = {
  game_id: string
  length: number
  max_attempts: number
}

export type GuessResponse = {
  bulls: number
  cows: number
  progress: number
  attempts_left: number
  status: 'in_progress' | 'won' | 'lost'
  secret?: string
}

async function handleError(res: Response): Promise<never> {
  try {
    const data = await res.json()
    if (data && typeof data === 'object') {
      if (typeof data.message === 'string' && data.message) {
        throw new Error(data.message)
      }
      if (data.detail === 'game_not_found') {
        throw new Error('Игра не найдена')
      }
    }
  } catch (_) {
    // fallthrough if response is not JSON or parsing failed
  }
  throw new Error('Ошибка сервера')
}

export async function newGame(): Promise<NewGameResponse> {
  const res = await fetch(`${BASE_URL}/api/new-game`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
  })
  if (!res.ok) {
    return handleError(res)
  }
  return res.json()
}

export async function makeGuess(gameId: string, guess: string): Promise<GuessResponse> {
  const res = await fetch(`${BASE_URL}/api/guess`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ game_id: gameId, guess }),
  })
  if (!res.ok) {
    return handleError(res)
  }
  return res.json()
}
