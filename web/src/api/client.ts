import axios from 'axios'

export const apiBaseUrl = (import.meta.env.VITE_API_BASE_URL as string | undefined) || '/api'

export const api = axios.create({
  baseURL: apiBaseUrl,
  timeout: 30000,
})

