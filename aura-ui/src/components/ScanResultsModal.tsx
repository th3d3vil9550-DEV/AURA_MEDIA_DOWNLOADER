'use client'
import { useEffect, useState, useCallback, useRef } from 'react'
import { X, Download, ExternalLink, Loader2, CheckCircle2, AlertCircle, Shield, Clock } from 'lucide-react'
import { api } from '@/lib/api'
import { MediaAsset } from '@/types'
import { formatBytes, truncate, cn } from '@/lib/utils'
import { useToast } from './Snackbar'

interface Props { scanId:string; url:string; onClose:()=>void; onDownload:(url:string,title?:string)=>void }

export default function ScanResultsModal({ scanId, url, onClose, onDownload }:Props) {
  const [status, setStatus] = useState<'scanning'|'completed'|'failed'>('scanning')
  const [media, setMedia] = useState<MediaAsset[]>([])
  const [error, setError] = useState('')
  const [downloading, setDownloading] = useState<Set<string>>(new Set())
  const [elapsed, setElapsed] = useState(0)
  const { toast } = useToast()
  const pollRef = useRef<ReturnType<typeof setInterval> | undefined>(undefined)
  const elapsedRef = useRef<ReturnType<typeof setInterval> | undefined>(undefined)

  useEffect(() => {
    elapsedRef.current = setInterval(()=>setElapsed(e=>e+1), 1000)
    return ()=>clearInterval(elapsedRef.current)
  }, [])

  const poll = useCallback(async () => {
    try {
      const r = await api.scan.get(scanId)
      if (r.status==='scanning'||!r.media_assets) return
      if (r.status==='failed') { setStatus('failed'); setError(r.error||'Unknown error'); return }
      setMedia(r.media_assets||[])
      setStatus('completed')
      clearInterval(pollRef.current)
      clearInterval(elapsedRef.current)
    } catch {}
  }, [scanId])

  useEffect(() => {
    poll()
    pollRef.current = setInterval(poll, 1500)
    const timeout = setTimeout(()=>{
      clearInterval(pollRef.current)
      if (status==='scanning') { setStatus('failed'); setError('Scan timed out after 60s') }
    }, 60000)
    return () => { clearInterval(pollRef.current); clearTimeout(timeout) }
  }, [poll])

  const handleDownload = async (asset: MediaAsset) => {
    if (!asset.downloadable) { toast('This media is DRM protected', 'error'); return }
    setDownloading(prev=>new Set(prev).add(asset.url))
    onDownload(asset.url, asset.title||undefined)
    toast('Download queued', 'success', asset.title||truncate(asset.url,50))
    setTimeout(()=>setDownloading(prev=>{const n=new Set(prev);n.delete(asset.url);return n}), 1200)
  }

  const typeColor = (t:string) => ({hls:'#8b5cf6',dash:'#8b5cf6',mp4:'#4f8ef7',webm:'#22d3ee',audio:'#10b981'})[t]||'#5a6a8a'

  return (
    <div className="fixed inset-0 flex items-center justify-center z-50 p-4 modal-backdrop"
      style={{background:'rgba(0,0,0,0.75)'}}
      onClick={e=>{if(e.target===e.currentTarget)onClose()}}>
      <div className="bg-[#0d1220] border border-[#1c2840] rounded-2xl w-full max-w-lg shadow-[0_25px_80px_rgba(0,0,0,0.6)] max-h-[85vh] flex flex-col modal-content">

        {/* Header */}
        <div className="flex items-center justify-between px-5 py-4 border-b border-[#161e35]">
          <div>
            <h2 className="text-sm font-semibold text-[#e2eaf8] flex items-center gap-2">
              {status==='scanning'&&<Loader2 className="w-3.5 h-3.5 text-[#4f8ef7] scan-spin"/>}
              {status==='completed'&&<CheckCircle2 className="w-3.5 h-3.5 text-[#10b981]"/>}
              {status==='failed'&&<AlertCircle className="w-3.5 h-3.5 text-[#ef4444]"/>}
              {status==='scanning'?'Scanning…':status==='completed'?`Found ${media.length} asset${media.length!==1?'s':''}`:' Scan Failed'}
            </h2>
            <p className="text-[10px] text-[#3a4560] mt-0.5 truncate max-w-xs">{url}</p>
          </div>
          <div className="flex items-center gap-2">
            {status==='scanning'&&(
              <div className="flex items-center gap-1 text-[10px] text-[#4a5a7a]">
                <Clock className="w-3 h-3"/>
                {elapsed}s
              </div>
            )}
            <button onClick={onClose} className="w-7 h-7 rounded-lg flex items-center justify-center text-[#4a5a7a] hover:text-[#e2eaf8] hover:bg-[#161e35] transition-all btn-press">
              <X className="w-4 h-4"/>
            </button>
          </div>
        </div>

        {/* Body */}
        <div className="flex-1 overflow-y-auto p-5">
          {status==='scanning'&&(
            <div className="py-10 text-center">
              <div className="relative w-14 h-14 mx-auto mb-4">
                <div className="absolute inset-0 rounded-full border-2 border-[#4f8ef730] border-t-[#4f8ef7] scan-spin"/>
                <div className="absolute inset-2 rounded-full border border-[#8b5cf640] border-b-[#8b5cf6]" style={{animation:'scan-spin 1.5s linear infinite reverse'}}/>
                <div className="absolute inset-0 flex items-center justify-center">
                  <span className="text-[#4f8ef7] text-xs font-bold">⊙</span>
                </div>
              </div>
              <p className="text-sm font-medium text-[#c0d0f0]">Scanning media…</p>
              <p className="text-xs text-[#3a4560] mt-1">Running 16 detection skills in parallel</p>
              <div className="flex justify-center gap-1.5 mt-3">
                {['Network','DOM','HLS','Variables','Players','MSE'].map(s=>(
                  <span key={s} className="text-[9px] px-2 py-0.5 rounded-full bg-[#4f8ef712] text-[#4f8ef7] border border-[#4f8ef720]">{s}</span>
                ))}
              </div>
            </div>
          )}

          {status==='failed'&&(
            <div className="py-10 text-center">
              <AlertCircle className="w-10 h-10 text-[#ef4444] mx-auto mb-3"/>
              <p className="text-sm font-semibold text-[#e2eaf8]">Scan Failed</p>
              <p className="text-xs text-[#ef4444] mt-1.5 max-w-xs mx-auto">{error}</p>
              <p className="text-[10px] text-[#3a4560] mt-3">Make sure the backend is running at localhost:8000</p>
            </div>
          )}

          {status==='completed'&&media.length===0&&(
            <div className="py-10 text-center">
              <Shield className="w-10 h-10 text-[#f97316] mx-auto mb-3"/>
              <p className="text-sm font-semibold text-[#e2eaf8]">No downloadable media found</p>
              <p className="text-xs text-[#5a6a8a] mt-1.5 max-w-xs mx-auto">
                The site may use DRM encryption, require login, or serve media through unsupported methods.
              </p>
            </div>
          )}

          {status==='completed'&&media.length>0&&(
            <div className="space-y-2">
              {media.map((asset,i)=>(
                <div key={i} className={`flex items-center gap-3 p-3 rounded-xl border transition-all duration-200 hover:border-[#2a3a5a] group ${!asset.downloadable?'opacity-60':''}`}
                  style={{background:'#0a0f1c',borderColor:'#161e35'}}>
                  <div className="flex-1 min-w-0">
                    <div className="flex items-center gap-2 mb-1 flex-wrap">
                      <span className="text-[9px] font-bold px-1.5 py-0.5 rounded uppercase tracking-wide"
                        style={{background:`${typeColor(asset.media_type)}20`,color:typeColor(asset.media_type)}}>
                        {asset.media_type}
                      </span>
                      <span className="text-[9px] text-[#4a5a7a]">{asset.confidence.toFixed(0)}% confidence</span>
                      {asset.width&&asset.height&&<span className="text-[9px] text-[#4a5a7a]">{asset.width}×{asset.height}</span>}
                      {!asset.downloadable&&<span className="text-[9px] text-[#ef4444] flex items-center gap-0.5"><Shield className="w-2.5 h-2.5"/>DRM</span>}
                    </div>
                    <p className="text-[11px] text-[#6a7a9a] truncate">{asset.title||truncate(asset.url,55)}</p>
                    {asset.file_size&&<p className="text-[9px] text-[#3a4560] mt-0.5">{formatBytes(asset.file_size)}</p>}
                  </div>
                  <div className="flex items-center gap-1 opacity-0 group-hover:opacity-100 transition-opacity">
                    <a href={asset.url} target="_blank" rel="noopener noreferrer"
                      className="tooltip-wrap w-7 h-7 rounded-lg flex items-center justify-center text-[#4a5a7a] hover:text-[#c0d0f0] hover:bg-[#161e35] transition-all">
                      <ExternalLink className="w-3.5 h-3.5"/>
                      <span className="tooltip">Open URL</span>
                    </a>
                    <button onClick={()=>handleDownload(asset)}
                      disabled={downloading.has(asset.url)||!asset.downloadable}
                      className={cn('tooltip-wrap w-7 h-7 rounded-lg flex items-center justify-center transition-all btn-press',
                        asset.downloadable?'text-[#4f8ef7] hover:bg-[#4f8ef718]':'text-[#2a3550] cursor-not-allowed')}>
                      {downloading.has(asset.url)?<Loader2 className="w-3.5 h-3.5 scan-spin"/>:<Download className="w-3.5 h-3.5"/>}
                      <span className="tooltip">{asset.downloadable?'Download':'DRM Protected'}</span>
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Footer */}
        {status==='completed'&&media.length>0&&(
          <div className="px-5 py-3 border-t border-[#161e35] flex justify-between items-center">
            <span className="text-[10px] text-[#3a4560]">{media.filter(m=>m.downloadable).length} downloadable</span>
            <button onClick={()=>{media.filter(m=>m.downloadable).forEach(m=>handleDownload(m))}}
              className="flex items-center gap-1.5 text-xs font-semibold text-white px-3 py-1.5 rounded-lg btn-press transition-all hover:shadow-[0_0_15px_rgba(79,142,247,0.3)]"
              style={{background:'linear-gradient(135deg,#4f8ef7,#8b5cf6)'}}>
              <Download className="w-3 h-3"/>Download All
            </button>
          </div>
        )}
      </div>
    </div>
  )
}
