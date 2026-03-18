import { render, screen } from '@testing-library/react'

import { StatusPill } from './StatusPill'

test('renders status text', () => {
  render(<StatusPill label="Running" />)
  expect(screen.getByText('Running')).toBeInTheDocument()
})

