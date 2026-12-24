import { render, screen, waitFor } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { http, HttpResponse, delay } from 'msw'
import { server } from '@/test/server'
import Game from './Game'

const NEW_GAME_URL = 'http://localhost:8000/api/new-game'
const GUESS_URL = 'http://localhost:8000/api/guess'

function renderGame() {
  return render(<Game />)
}

describe('Game', () => {
  // По-умолчанию сервер настроен в setup.ts с onUnhandledRequest: 'error'
  // В каждом тесте ждём загрузки поля ввода после запроса new-game

  test('Отображение (Критерий №8)', async () => {
    renderGame()
    expect(await screen.findByText('Быки и коровы')).toBeInTheDocument()
    expect(await screen.findByLabelText(/Введите 4 уникальные цифры/i)).toBeInTheDocument()
    expect(screen.getByRole('button', { name: 'Проверить' })).toBeInTheDocument()
  })

  describe('Валидация (Критерий №9)', () => {
    test('повторы цифр', async () => {
      let guessCalls = 0
      server.use(
        http.post(GUESS_URL, async () => {
          guessCalls++
          return HttpResponse.json({ bulls: 0, cows: 0, progress: 0, attempts_left: 10, status: 'playing' })
        })
      )
      renderGame()
      const input = await screen.findByLabelText(/Введите 4 уникальные цифры/i)
      const button = screen.getByRole('button', { name: 'Проверить' })
      await userEvent.type(input, '1123')
      await userEvent.click(button)
      expect(await screen.findByRole('alert')).toHaveTextContent('Цифры не должны повторяться')
      await waitFor(() => expect(guessCalls).toBe(0))
    })

    test('меньше 4 символов', async () => {
      renderGame()
      const input = await screen.findByLabelText(/Введите 4 уникальные цифры/i)
      const button = screen.getByRole('button', { name: 'Проверить' })
      await userEvent.type(input, '12')
      await userEvent.click(button)
      expect(await screen.findByRole('alert')).toHaveTextContent('Нужно 4 цифры')
    })

    test('нецифровые символы', async () => {
      renderGame()
      const input = await screen.findByLabelText(/Введите 4 уникальные цифры/i)
      const button = screen.getByRole('button', { name: 'Проверить' })
      await userEvent.type(input, '12a4')
      await userEvent.click(button)
      expect(await screen.findByRole('alert')).toHaveTextContent('Только цифры')
    })
  })

  test('Успешный ход (Критерий №10)', async () => {
    // MSW хэндлер по умолчанию уже возвращает playing
    renderGame()
    const input = await screen.findByLabelText(/Введите 4 уникальные цифры/i)
    const button = screen.getByRole('button', { name: 'Проверить' })
    await userEvent.clear(input)
    await userEvent.type(input, '1234')
    await userEvent.click(button)
    // Текст разбит элементами (<p>Быки: <span>1</span>, Коровы: <span>2</span>) и может дублироваться
    const bulls = await screen.findAllByText((_, node) => Boolean(node && node.textContent && /Быки:\s*1/i.test(node.textContent)))
    expect(bulls.length).toBeGreaterThan(0)
    const cows = screen.getAllByText((_, node) => Boolean(node && node.textContent && /Коровы:\s*2/i.test(node.textContent)))
    expect(cows.length).toBeGreaterThan(0)
    expect(screen.getByText(/Осталось попыток: 9/i)).toBeInTheDocument()
  })

  test('Состояние загрузки (Критерий №10)', async () => {
    server.use(
      http.post(GUESS_URL, async () => {
        await delay(500)
        return HttpResponse.json({ bulls: 1, cows: 2, progress: 50, attempts_left: 9, status: 'playing' })
      })
    )
    renderGame()
    const input = await screen.findByLabelText(/Введите 4 уникальные цифры/i)
    const button = screen.getByRole('button', { name: 'Проверить' })
    await userEvent.clear(input)
    await userEvent.type(input, '1234')
    await userEvent.click(button)
    expect(button).toBeDisabled()
    expect(button).toHaveTextContent('Проверка…')
    await waitFor(() => expect(button).not.toBeDisabled())
  })

  test('Ошибка сервера (Критерий №10)', async () => {
    let calls = 0
    server.use(
      http.post(GUESS_URL, async () => {
        calls++
        return new HttpResponse(JSON.stringify({ detail: 'server_error' }), { status: 500, headers: { 'Content-Type': 'application/json' } })
      })
    )
    renderGame()
    const input = await screen.findByLabelText(/Введите 4 уникальные цифры/i)
    const button = screen.getByRole('button', { name: 'Проверить' })
    await userEvent.clear(input)
    await userEvent.type(input, '1234')
    await userEvent.click(button)
    const alert = await screen.findByRole('alert')
    expect(alert).toBeInTheDocument()
    const retry = screen.getByRole('button', { name: /Повторить/i })
    await userEvent.click(retry)
    await waitFor(() => expect(calls).toBe(2))
  })

  test('Победа — сквозной сценарий (Критерий №11)', async () => {
    server.use(
      http.post(GUESS_URL, async () => {
        return HttpResponse.json({ bulls: 4, cows: 0, progress: 100, attempts_left: 10, status: 'won', secret: '7569' })
      })
    )
    renderGame()
    const input = await screen.findByLabelText(/Введите 4 уникальные цифры/i)
    const button = screen.getByRole('button', { name: 'Проверить' })
    await userEvent.clear(input)
    await userEvent.type(input, '7569')
    await userEvent.click(button)
    expect(await screen.findByText(/Победа!/i)).toBeInTheDocument()
    expect(screen.getByText(/7569/)).toBeInTheDocument()
    expect(screen.getByRole('button', { name: /Играть снова/i })).toBeInTheDocument()
  })

  test('Защита от двойной отправки (Критерий №7)', async () => {
    let guessCalls = 0
    server.use(
      http.post(GUESS_URL, async () => {
        guessCalls++
        await delay(1000)
        return HttpResponse.json({ bulls: 1, cows: 2, progress: 50, attempts_left: 9, status: 'playing' })
      })
    )
    renderGame()
    const input = await screen.findByLabelText(/Введите 4 уникальные цифры/i)
    const button = screen.getByRole('button', { name: 'Проверить' })
    await userEvent.clear(input)
    await userEvent.type(input, '1234')
    await userEvent.click(button)
    // во время ожидания пытаемся повторно отправить
    await userEvent.type(input, '{enter}')
    await userEvent.click(button)
    await waitFor(() => expect(guessCalls).toBe(1))
  })
})
