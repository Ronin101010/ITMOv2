import { render, screen } from '@testing-library/react'

describe('smoke', () => {
  it('sets up jest-dom and msw server', () => {
    render(<div>привет</div>)
    expect(screen.getByText('привет')).toBeInTheDocument()
  })
})
