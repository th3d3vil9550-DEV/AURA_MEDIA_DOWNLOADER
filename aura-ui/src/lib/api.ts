const BASE = typeof window !== 'undefined'
  ? (process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000')
  : 'http://localhost:8000'

async function req<T>(path: string, opts?: RequestInit): Promise<T> {
  const res = await fetch(`${BASE}${path}`, {
    headers: { 'Content-Type': 'application/json', ...opts?.headers },
    ...opts,
  })
  if (!res.ok) { const e = await res.text(); throw new Error(e || `HTTP ${res.status}`) }
  return res.json()
}

export const api = {
  health: () => req<{status:string;version?:string;application?:string}>('/health'),
  scan: {
    start:  (url: string) => req<{scan_id:string;status:string}>('/api/v1/scan/start', {method:'POST', body:JSON.stringify({url})}),
    get:    (id: string)  => req<any>(`/api/v1/scan/${id}`),
    media:  (id: string)  => req<any[]>(`/api/v1/scan/${id}/media`),
    delete: (id: string)  => req<{deleted:boolean}>(`/api/v1/scan/${id}`, {method:'DELETE'}),
  },
  download: {
    start:    (media_url:string, filename?:string) => req<{download_id:string;status:string}>('/api/v1/download/start', {method:'POST', body:JSON.stringify({media_url,filename})}),
    status:   (id:string) => req<any>(`/api/v1/download/${id}`),
    progress: (id:string) => req<any>(`/api/v1/download/${id}/progress`),
    cancel:   (id:string) => req<{cancelled:boolean}>(`/api/v1/download/${id}/cancel`, {method:'POST'}),
  },
  history: {
    list: () => req<any[]>('/api/v1/history').catch(() => [] as any[]),
  },
}
