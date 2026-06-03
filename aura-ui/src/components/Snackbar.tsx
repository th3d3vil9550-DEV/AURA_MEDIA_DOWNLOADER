'use client'
import { useEffect, useState, createContext, useContext, useCallback, useRef } from 'react'
import { CheckCircle2, XCircle, Info, AlertTriangle, X } from 'lucide-react'
import { Snack, SnackType } from '@/types'

interface SnackCtx { toast: (msg: string, type?: SnackType, detail?: string) => void }
const Ctx = createContext<SnackCtx>({ toast: () => {} })
export const useToast = () => useContext(Ctx)

function SnackItem({ snack, onRemove }: { snack: Snack; onRemove: (id: string) => void }) {
  const [exiting, setExiting] = useState(false)
  const timerRef = useRef<ReturnType<typeof setTimeout> | undefined>(undefined)

  const dismiss = useCallback(() => {
    setExiting(true)
    timerRef.current = setTimeout(() => onRemove(snack.id), 260)
  }, [snack.id, onRemove])

  useEffect(() => {
    timerRef.current = setTimeout(dismiss, 4200)
    return () => clearTimeout(timerRef.current)
  }, [dismiss])

  const cfg = {
    success: { icon: CheckCircle2, color: '#10b981', bg: 'rgba(16,185,129,0.12)', border: 'rgba(16,185,129,0.3)' },
    error:   { icon: XCircle,       color: '#ef4444', bg: 'rgba(239,68,68,0.12)',   border: 'rgba(239,68,68,0.3)' },
    info:    { icon: Info,           color: '#4f8ef7', bg: 'rgba(79,142,247,0.12)', border: 'rgba(79,142,247,0.3)' },
    warning: { icon: AlertTriangle,  color: '#f97316', bg: 'rgba(249,115,22,0.12)', border: 'rgba(249,115,22,0.3)' },
  }[snack.type]
  const Icon = cfg.icon

  return (
    <div className={`flex items-start gap-3 px-4 py-3 rounded-xl border shadow-2xl min-w-[280px] max-w-[360px] cursor-pointer ${exiting?'snack-exit':'snack-enter'}`}
      style={{ background: cfg.bg, borderColor: cfg.border, backdropFilter: 'blur(16px)' }}
      onClick={dismiss}>
      <Icon className="w-4 h-4 flex-shrink-0 mt-0.5" style={{ color: cfg.color }} />
      <div className="flex-1 min-w-0">
        <p className="text-sm font-medium text-[#e2eaf8] leading-snug">{snack.message}</p>
        {snack.detail && <p className="text-xs text-[#6a7a9a] mt-0.5 truncate">{snack.detail}</p>}
      </div>
      <button className="flex-shrink-0 text-[#3a4560] hover:text-[#6a7a9a] transition-colors">
        <X className="w-3.5 h-3.5" />
      </button>
    </div>
  )
}

export function SnackbarProvider({ children }: { children: React.ReactNode }) {
  const [snacks, setSnacks] = useState<Snack[]>([])

  const toast = useCallback((message: string, type: SnackType = 'info', detail?: string) => {
    const id = `${Date.now()}-${Math.random()}`
    setSnacks(prev => [...prev.slice(-4), { id, type, message, detail }])
  }, [])

  const remove = useCallback((id: string) => {
    setSnacks(prev => prev.filter(s => s.id !== id))
  }, [])

  return (
    <Ctx.Provider value={{ toast }}>
      {children}
      <div className="fixed bottom-5 right-5 flex flex-col gap-2.5 z-[9999] pointer-events-none">
        {snacks.map(s => (
          <div key={s.id} className="pointer-events-auto">
            <SnackItem snack={s} onRemove={remove} />
          </div>
        ))}
      </div>
    </Ctx.Provider>
  )
}
