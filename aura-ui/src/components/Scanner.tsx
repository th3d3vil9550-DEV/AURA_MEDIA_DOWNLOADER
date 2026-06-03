'use client'
import { useState, useRef, useCallback } from 'react'
import { Scan, ChevronDown, Link2, Loader2, X, Youtube, Instagram, Twitter, Music2, Facebook, Video, Plus } from 'lucide-react'
import { api } from '@/lib/api'
import { cn } from '@/lib/utils'
import { useToast } from './Snackbar'

const PLATFORMS = [
  {label:'YouTube',color:'#ff0000'},{label:'Instagram',color:'#e1306c'},
  {label:'X (Twitter)',color:'#1da1f2'},{label:'TikTok',color:'#69c9d0'},
  {label:'Facebook',color:'#1877f2'},{label:'Vimeo',color:'#1ab7ea'},
]
const MODES = ['Smart Detect','Network Only','DOM Analysis','Force HLS','Force DASH']

interface Props { onScanStarted:(scanId:string, url:string)=>void; disabled?:boolean }

export default function Scanner({ onScanStarted, disabled }:Props) {
  const [url, setUrl] = useState('')
  const [mode, setMode] = useState('Smart Detect')
  const [modeOpen, setModeOpen] = useState(false)
  const [scanning, setScanning] = useState(false)
  const inputRef = useRef<HTMLInputElement>(null)
  const { toast } = useToast()

  const handleScan = useCallback(async () => {
    const raw = url.trim()
    if (!raw) { toast('Please paste a URL first', 'warning'); inputRef.current?.focus(); return }
    let u = raw
    if (!u.startsWith('http://') && !u.startsWith('https://')) u = 'https://'+u
    try { new URL(u) } catch { toast('Invalid URL format', 'error'); return }

    setScanning(true)
    try {
      const r = await api.scan.start(u)
      onScanStarted(r.scan_id, u)
      setUrl('')
      toast('Scan started — detecting media assets…', 'info', u)
    } catch (e:any) {
      toast('Scan failed', 'error', e.message || 'Backend may not be running')
    } finally {
      setScanning(false)
    }
  }, [url, onScanStarted, toast])

  return (
    <div className="relative overflow-hidden rounded-2xl border border-[#1c2840] p-5 fade-up"
      style={{background:'linear-gradient(135deg,#0a0f1e 0%,#0d1428 60%,#0a1020 100%)'}}>

      {/* Decorative triangle */}
      <div className="absolute right-5 top-1/2 -translate-y-1/2 pointer-events-none select-none float-anim">
        <svg width="140" height="140" viewBox="0 0 200 200">
          <defs>
            <linearGradient id="triG" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stopColor="#4f8ef7" stopOpacity="0.8"/>
              <stop offset="100%" stopColor="#8b5cf6" stopOpacity="0.3"/>
            </linearGradient>
            <filter id="gf"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
          </defs>
          <polygon points="100,18 184,168 16,168" fill="none" stroke="url(#triG)" strokeWidth="2" filter="url(#gf)"/>
          <polygon points="100,38 166,158 34,158" fill="none" stroke="url(#triG)" strokeWidth="1" opacity="0.3"/>
          <polygon points="100,58 148,148 52,148" fill="none" stroke="url(#triG)" strokeWidth="0.5" opacity="0.15"/>
        </svg>
      </div>

      <div className="relative pr-36">
        <h1 className="text-xl font-bold mb-0.5">
          <span className="text-aura">AURA</span>
          <span className="text-[#e2eaf8] ml-2 font-light">Media Downloader</span>
        </h1>
        <p className="text-[#4a5a7a] text-xs mb-4">Intelligent. Fast. Accurate. Built for every platform.</p>

        {/* Input row */}
        <div className="flex gap-2">
          <div className="flex-1 relative group">
            <Link2 className={`absolute left-3 top-1/2 -translate-y-1/2 w-3.5 h-3.5 transition-colors ${url?'text-[#4f8ef7]':'text-[#2a3550]'} group-focus-within:text-[#4f8ef7]`}/>
            <input ref={inputRef} type="text" value={url}
              onChange={e=>setUrl(e.target.value)}
              onKeyDown={e=>e.key==='Enter'&&handleScan()}
              placeholder="Paste your video URL here..."
              disabled={disabled||scanning}
              className="w-full h-10 bg-[#070a14] border border-[#1c2840] rounded-xl pl-10 pr-9 text-sm text-[#e2eaf8] placeholder-[#2a3550] outline-none transition-all duration-200 focus:border-[#4f8ef750] focus:shadow-[0_0_0_3px_rgba(79,142,247,0.07)] disabled:opacity-50"
            />
            {url&&<button onClick={()=>setUrl('')} className="absolute right-3 top-1/2 -translate-y-1/2 text-[#3a4560] hover:text-[#6a7a9a] transition-colors"><X className="w-3 h-3"/></button>}
          </div>

          {/* Mode dropdown */}
          <div className="relative">
            <button onClick={()=>setModeOpen(!modeOpen)}
              className="h-10 px-3 bg-[#070a14] border border-[#1c2840] rounded-xl flex items-center gap-1.5 text-xs text-[#6a7a9a] hover:border-[#2a3a5a] hover:text-[#90a8d0] transition-all">
              <span className="text-[#4f8ef7] text-sm">✦</span>
              <span className="hidden sm:inline text-[11px]">{mode}</span>
              <ChevronDown className={`w-3 h-3 transition-transform ${modeOpen?'rotate-180':''}`}/>
            </button>
            {modeOpen&&(
              <div className="absolute top-full mt-1.5 right-0 w-44 bg-[#0d1220] border border-[#1c2840] rounded-xl py-1.5 z-50 shadow-2xl modal-content">
                {MODES.map(m=>(
                  <button key={m} onClick={()=>{setMode(m);setModeOpen(false)}}
                    className={cn('w-full text-left px-3.5 py-2 text-xs transition-colors',
                      m===mode?'text-[#4f8ef7] bg-[#4f8ef710]':'text-[#6a7a9a] hover:text-[#c0d0f0] hover:bg-[#ffffff06]')}>
                    {m===mode&&<span className="mr-2">✓</span>}{m}
                  </button>
                ))}
              </div>
            )}
          </div>

          {/* Scan button */}
          <button onClick={handleScan} disabled={scanning||disabled}
            className="h-10 px-5 rounded-xl font-semibold text-sm text-white flex items-center gap-2 btn-press transition-all duration-200 disabled:opacity-60 disabled:cursor-not-allowed hover:shadow-[0_0_20px_rgba(79,142,247,0.35)]"
            style={{background:'linear-gradient(135deg,#4f8ef7,#8b5cf6)'}}>
            {scanning?<><Loader2 className="w-3.5 h-3.5 scan-spin"/>Scanning…</>:<><Scan className="w-3.5 h-3.5"/>Scan</>}
          </button>
        </div>

        {/* Platform quick access */}
        <div className="flex flex-wrap gap-1.5 mt-3">
          {PLATFORMS.map(({label,color})=>(
            <button key={label} onClick={()=>{ setUrl(`https://www.${label.toLowerCase().replace(' (twitter)','').trim()}.com/`); inputRef.current?.focus() }}
              className="flex items-center gap-1.5 px-2.5 py-1 rounded-lg text-[11px] bg-[#070a14] border border-[#1c2840] text-[#6a7a9a] hover:border-[#2a3a5a] hover:text-[#c0d0f0] transition-all btn-press">
              <span className="w-2 h-2 rounded-full flex-shrink-0" style={{background:color}}/>
              {label}
            </button>
          ))}
          <button className="flex items-center gap-1 px-2.5 py-1 rounded-lg text-[11px] bg-[#070a14] border border-[#1c2840] text-[#6a7a9a] hover:border-[#2a3a5a] transition-all btn-press">
            <Plus className="w-3 h-3"/>More
          </button>
        </div>
      </div>
    </div>
  )
}
