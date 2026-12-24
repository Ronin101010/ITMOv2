import { useEffect, useState } from 'react'
import { newGame, makeGuess, type GuessResponse } from '@/api'
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/card'
import { Label } from '@/components/ui/label'
import { Input } from '@/components/ui/input'
import { Button } from '@/components/ui/button'
import { Progress } from '@/components/ui/progress'

export function Game() {
  const [gameId, setGameId] = useState<string | null>(null)
  const [guess, setGuess] = useState('')
  const [clientError, setClientError] = useState<string | null>(null)
  const [serverError, setServerError] = useState<string | null>(null)
  const [isSubmitting, setIsSubmitting] = useState(false)
  const [result, setResult] = useState<GuessResponse | null>(null)

  async function startNewGame() {
    setGameId(null)
    setGuess('')
    setClientError(null)
    setServerError(null)
    setIsSubmitting(false)
    setResult(null)
    try {
      const data = await newGame()
      setGameId(data.game_id)
    } catch (e) {
      const msg = e instanceof Error ? e.message : 'Ошибка сервера'
      setServerError(msg)
    }
  }

  useEffect(() => {
    startNewGame()
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault()
    if (isSubmitting) return

    setClientError(null)
    setServerError(null)

    const value = guess.trim()
    if (value.length !== 4) {
      setClientError('Нужно 4 цифры')
      return
    }
    if (!/^[0-9]{4}$/.test(value)) {
      setClientError('Только цифры')
      return
    }
    const hasDupes = new Set(value.split('')).size !== 4
    if (hasDupes) {
      setClientError('Цифры не должны повторяться')
      return
    }

    if (!gameId) {
      setServerError('Игра не найдена')
      return
    }

    setIsSubmitting(true)
    try {
      const data = await makeGuess(gameId, value)
      setResult(data)
    } catch (e: unknown) {
      const msg = e instanceof Error ? e.message : 'Ошибка сервера'
      setServerError(msg)
    } finally {
      setIsSubmitting(false)
    }
  }

  if (!gameId) {
    return (
      <Card className="max-w-md mx-auto mt-10 p-6 sm:px-4">
        <CardHeader>
          <CardTitle>Загрузка…</CardTitle>
        </CardHeader>
      </Card>
    )
  }

  return (
    <Card className="max-w-md mx-auto mt-10 p-6 sm:px-4">
      <CardHeader>
        <CardTitle>Быки и коровы</CardTitle>
      </CardHeader>
      <CardContent>
        <form onSubmit={handleSubmit} className="space-y-3">
          <div>
            <Label htmlFor="guess">Введите 4 уникальные цифры</Label>
            <Input
              id="guess"
              maxLength={4}
              value={guess}
              onChange={(e) => setGuess(e.target.value)}
              aria-invalid={!!clientError}
              aria-describedby="guess-error"
              placeholder="Напр.: 1234"
            />
            {clientError && (
              <p id="guess-error" role="alert" className="text-destructive text-sm mt-1">
                {clientError}
              </p>
            )}
          </div>

          <div className="flex items-center gap-2">
            <Button type="submit" disabled={isSubmitting}>
              {isSubmitting ? 'Проверка…' : 'Проверить'}
            </Button>
            {serverError && (
              <>
                <p role="alert" className="text-destructive text-sm mt-1">
                  {serverError}
                </p>
                <Button type="button" variant="ghost" onClick={handleSubmit as any}>
                  Повторить
                </Button>
              </>
            )}
          </div>

          {result && (
            <div className="space-y-2 pt-2">
              <p>
                Быки: <span className="font-medium">{result.bulls}</span>, Коровы:{' '}
                <span className="font-medium">{result.cows}</span>
              </p>
              <Progress value={result.progress} />
              <p>Осталось попыток: {result.attempts_left}</p>

              {result.status === 'won' && (
                <div className="space-y-2">
                  <p className="text-green-600">Победа! Число: {result.secret}</p>
                  <Button type="button" onClick={startNewGame}>Играть снова</Button>
                </div>
              )}
              {result.status === 'lost' && (
                <div className="space-y-2">
                  <p className="text-destructive">Попытки закончились. Загадано: {result.secret}</p>
                  <Button type="button" onClick={startNewGame}>Играть снова</Button>
                </div>
              )}
            </div>
          )}
        </form>
      </CardContent>
    </Card>
  )
}

export default Game
