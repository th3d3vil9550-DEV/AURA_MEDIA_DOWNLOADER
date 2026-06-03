'use client'
import { useState, useRef, useEffect } from 'react'
import { Search, Bell, Moon, Settings, Keyboard, Wifi, WifiOff } from 'lucide-react'

interface Props { backendOnline: boolean; onSearch?: (q:string)=>void }

export default function Header({ backendOnline, onSearch }: Props) {
  const [q, setQ] = useState('')
  const [focused, setFocused] = useState(false)
  const [notifOpen, setNotifOpen] = useState(false)
  const ref = useRef<HTMLDivElement>(null)

  useEffect(() => {
    const handler = (e:MouseEvent) => { if(ref.current&&!ref.current.contains(e.target as Node)) setNotifOpen(false) }
    document.addEventListener('mousedown', handler)
    return () => document.removeEventListener('mousedown', handler)
  }, [])

  useEffect(() => {
    const handler = (e:KeyboardEvent) => { if((e.ctrlKey||e.metaKey)&&e.key==='k') { e.preventDefault(); document.getElementById('main-search')?.focus() } }
    window.addEventListener('keydown', handler)
    return () => window.removeEventListener('keydown', handler)
  }, [])

  return (
    <header className="h-13 flex items-center px-5 gap-4 border-b border-[#161e35] bg-[#090d18] flex-shrink-0 z-30" style={{minHeight:'52px'}}>
      {/* Search */}
      <div className="flex-1 max-w-sm">
        <div className={`relative transition-all duration-200 ${focused?'scale-[1.01]':''}`}>
          <Search className={`absolute left-3 top-1/2 -translate-y-1/2 w-3.5 h-3.5 transition-colors ${focused?'text-[#4f8ef7]':'text-[#2a3550]'}`}/>
          <input id="main-search" type="text" placeholder="Search anything..."
            value={q}
            onChange={e=>{setQ(e.target.value);onSearch?.(e.target.value)}}
            onFocus={()=>setFocused(true)}
            onBlur={()=>setFocused(false)}
            className="w-full h-8 bg-[#0d1220] border border-[#161e35] rounded-lg pl-9 pr-16 text-xs text-[#e2eaf8] placeholder-[#2a3550] outline-none transition-all duration-200 focus:border-[#4f8ef730] focus:shadow-[0_0_0_3px_rgba(79,142,247,0.08)]"
          />
          <div className="absolute right-2 top-1/2 -translate-y-1/2 flex gap-0.5">
            <kbd className="text-[9px] text-[#2a3550] bg-[#161e35] px-1 py-0.5 rounded font-mono">Ctrl</kbd>
            <kbd className="text-[9px] text-[#2a3550] bg-[#161e35] px-1 py-0.5 rounded font-mono">K</kbd>
          </div>
        </div>
      </div>

      <div className="flex items-center gap-1 ml-auto">
        {/* Backend status pill */}
        <div className={`flex items-center gap-1.5 px-2.5 py-1 rounded-full text-[10px] font-medium mr-1 transition-all duration-500 ${backendOnline?'bg-[#10b98115] text-[#10b981] border border-[#10b98130]':'bg-[#ef444415] text-[#ef4444] border border-[#ef444430]'}`}>
          {backendOnline?<Wifi className="w-3 h-3"/>:<WifiOff className="w-3 h-3"/>}
          {backendOnline?'Connected':'Offline'}
        </div>

        {/* Notifications */}
        <div ref={ref} className="relative">
          <button onClick={()=>setNotifOpen(!notifOpen)}
            className="relative w-8 h-8 flex items-center justify-center rounded-lg text-[#4a5a7a] hover:text-[#90a8d0] hover:bg-[#161e35] transition-all">
            <Bell className="w-4 h-4"/>
            <span className="absolute -top-0.5 -right-0.5 w-4 h-4 rounded-full text-[9px] font-bold flex items-center justify-center text-white" style={{background:'#8b5cf6'}}>3</span>
          </button>
          {notifOpen&&(
            <div className="absolute right-0 top-full mt-2 w-72 bg-[#0f1525] border border-[#1c2840] rounded-xl shadow-2xl z-50 overflow-hidden modal-content">
              <div className="px-4 py-3 border-b border-[#161e35] flex items-center justify-between">
                <span className="text-sm font-semibold text-[#e2eaf8]">Notifications</span>
                <span className="text-[10px] text-[#4f8ef7] cursor-pointer hover:underline">Mark all read</span>
              </div>
              {[
                {t:'success',msg:'Download completed',detail:'Nature_8K_HDR.mp4 · 1.2 GB',time:'2m ago'},
                {t:'info',msg:'Scan completed',detail:'Found 3 media assets',time:'8m ago'},
                {t:'error',msg:'Download failed',detail:'Video unavailable or DRM protected',time:'15m ago'},
              ].map((n,i)=>(
                <div key={i} className="flex items-start gap-3 px-4 py-3 hover:bg-[#161e35] transition-colors cursor-pointer border-b border-[#0d1220]">
                  <div className={`w-2 h-2 rounded-full mt-1.5 flex-shrink-0 ${n.t==='success'?'bg-[#10b981]':n.t==='error'?'bg-[#ef4444]':'bg-[#4f8ef7]'}`}/>
                  <div className="flex-1 min-w-0">
                    <p className="text-xs font-medium text-[#c0d0f0]">{n.msg}</p>
                    <p className="text-[10px] text-[#4a5a7a] mt-0.5 truncate">{n.detail}</p>
                  </div>
                  <span className="text-[9px] text-[#2a3550] flex-shrink-0">{n.time}</span>
                </div>
              ))}
            </div>
          )}
        </div>

        <button className="w-8 h-8 flex items-center justify-center rounded-lg text-[#4a5a7a] hover:text-[#90a8d0] hover:bg-[#161e35] transition-all">
          <Moon className="w-4 h-4"/>
        </button>
        <button className="w-8 h-8 flex items-center justify-center rounded-lg text-[#4a5a7a] hover:text-[#90a8d0] hover:bg-[#161e35] transition-all">
          <Settings className="w-4 h-4"/>
        </button>
        <div className="w-7 h-7 rounded-full ml-1 flex items-center justify-center text-[10px] font-bold text-white cursor-pointer hover:scale-105 transition-transform"
          style={{background:'linear-gradient(135deg,#4f8ef7,#8b5cf6)'}}>
          AU
        </div>
      </div>
    </header>
  )
}
