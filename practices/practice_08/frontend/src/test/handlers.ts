import { http, HttpResponse } from 'msw'

export const handlers = [
  http.post('http://localhost:8000/api/new-game', () => {
    return HttpResponse.json({ game_id: 'test-game-id', length: 4, max_attempts: 10 })
  }),
  http.post('http://localhost:8000/api/guess', async () => {
    return HttpResponse.json({ bulls: 1, cows: 2, progress: 50, attempts_left: 9, status: 'playing' })
  }),
]
