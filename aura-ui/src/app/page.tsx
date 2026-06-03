'use client'
import { useState, useEffect, useCallback, useRef } from 'react'
import Sidebar from '@/components/Sidebar'
import Header from '@/components/Header'
import Scanner from '@/components/Scanner'
import StatsCards from '@/components/StatsCards'
import ActiveDownloads from '@/components/ActiveDownloads'
import SystemStatusPanel from '@/components/SystemStatusPanel'
import ScanResultsModal from '@/components/ScanResultsModal'
import { DownloadTask } from '@/types'
import { api } from '@/lib/api'
import { getPlatformFromUrl } from '@/lib/utils'
import { useToast } from '@/components/Snackbar'

const DEMO: DownloadTask[] = [
  { download_id:'d1', media_url:'https://youtube.com/watch?v=abc', output_path:'', status:'downloading',
    progress:82, downloaded_bytes:1.97*1024**3, total_bytes:2.4*1024**3,
    speed_bytes_per_second:12.4*1024*1024, created_at:new Date().toISOString(),
    title:'The Future of Space Exploration 4K', platform:'YouTube', resolution:'2160p' },
  { download_id:'d2', media_url:'https://tiktok.com/@user/video/123', output_path:'', status:'downloading',
    progress:56, downloaded_bytes:672*1024*1024, total_bytes:1.2*1024**3,
    speed_bytes_per_second:8.7*1024*1024, created_at:new Date().toISOString(),
    title:'Beautiful Nature in 8K HDR', platform:'TikTok', resolution:'1080p' },
  { download_id:'d3', media_url:'https://instagram.com/reel/abc', output_path:'', status:'downloading',
    progress:34, downloaded_bytes:302*1024*1024, total_bytes:890*1024*1024,
    speed_bytes_per_second:6.1*1024*1024, created_at:new Date().toISOString(),
    title:'Cinematic Travel Video', platform:'Instagram', resolution:'1080p' },
  { download_id:'d4', media_url:'https://vimeo.com/123456', output_path:'', status:'downloading',
    progress:12, downloaded_bytes:192*1024*1024, total_bytes:1.6*1024**3,
    speed_bytes_per_second:4.3*1024*1024, created_at:new Date().toISOString(),
    title:'Creative Motion Graphics', platform:'Vimeo', resolution:'1440p' },
]

export default function Dashboard() {
  const [section, setSection] = useState('dashboard')
  const [downloads, setDownloads] = useState<DownloadTask[]>(DEMO)
  const [scanModal, setScanModal] = useState<{scanId:string;url:string}|null>(null)
  const [backendOnline, setBackendOnline] = useState(false)
  const [stats, setStats] = useState({ totalDownloads:1254, totalSizeBytes:1.28*1024**4, successRate:99.2, timeSavedSeconds:174720, weeklyChange:{downloads:18.6,size:12.4,successRate:2.7,timeSaved:23.1} })
  const { toast } = useToast()
  const pollRefs = useRef<Map<string,ReturnType<typeof setInterval>>>(new Map())

  // -- Health check --
  useEffect(() => {
    const check = async () => {
      try {
        await api.health()
        if (!backendOnline) toast('Backend connected', 'success', 'localhost:8000 is online')
        setBackendOnline(true)
      } catch {
        if (backendOnline) toast('Backend disconnected', 'error', 'Reconnecting…')
        setBackendOnline(false)
      }
    }
    check()
    const t = setInterval(check, 8000)
    return () => clearInterval(t)
  }, [backendOnline])

  // -- Animate demo progress --
  useEffect(() => {
    const t = setInterval(() => {
      setDownloads(prev => prev.map(d => {
        if (d.status !== 'downloading') return d
        const p = Math.min(100, d.progress + Math.random()*0.6+0.1)
        if (p >= 100) {
          toast('Download completed! 🎉', 'success', d.title)
          return { ...d, progress:100, status:'completed', completed_at:new Date().toISOString() }
        }
        const newBytes = Math.round(d.total_bytes * p/100)
        return { ...d, progress:p, downloaded_bytes:newBytes }
      }))
    }, 900)
    return () => clearInterval(t)
  }, [])

  // -- Live poll active downloads from backend --
  const startPolling = useCallback((id: string) => {
    if (!backendOnline) return
    const interval = setInterval(async () => {
      try {
        const prog = await api.download.progress(id)
        setDownloads(prev => prev.map(d => {
          if (d.download_id !== id) return d
          const updated = { ...d, progress:prog.progress||d.progress, status:prog.status||d.status }
          if (prog.status==='completed' && d.status!=='completed') {
            toast('Download completed! 🎉', 'success', d.title)
            clearInterval(pollRefs.current.get(id))
            pollRefs.current.delete(id)
          }
          if (prog.status==='failed' && d.status!=='failed') {
            toast('Download failed', 'error', d.title)
            clearInterval(pollRefs.current.get(id))
            pollRefs.current.delete(id)
          }
          return updated
        }))
      } catch {}
    }, 2000)
    pollRefs.current.set(id, interval)
  }, [backendOnline])

  useEffect(() => () => { pollRefs.current.forEach(t=>clearInterval(t)) }, [])

  const handleScanStarted = useCallback((scanId:string, url:string) => {
    setScanModal({ scanId, url })
  }, [])

  const handleDownload = useCallback(async (mediaUrl:string, title?:string) => {
    const id = `task-${Date.now()}`
    const platform = getPlatformFromUrl(mediaUrl)
    const task: DownloadTask = {
      download_id:id, media_url:mediaUrl, output_path:'', status:'queued', progress:0,
      downloaded_bytes:0, total_bytes:0, speed_bytes_per_second:0,
      created_at:new Date().toISOString(), title:title||'Queued…', platform,
    }
    setDownloads(prev=>[task,...prev])
    setScanModal(null)

    if (backendOnline) {
      try {
        const res = await api.download.start(mediaUrl)
        const realId = res.download_id
        setDownloads(prev=>prev.map(d=>d.download_id===id?{...d,download_id:realId,status:'downloading'}:d))
        startPolling(realId)
        toast('Download started', 'success', title||mediaUrl)
      } catch(e:any) {
        setDownloads(prev=>prev.map(d=>d.download_id===id?{...d,status:'failed',error:e.message}:d))
        toast('Failed to start download', 'error', e.message)
      }
    } else {
      setTimeout(()=>setDownloads(prev=>prev.map(d=>d.download_id===id?{...d,status:'downloading',progress:2}:d)), 600)
      toast('Demo mode — download simulated', 'info', 'Start the backend to download for real')
    }
  }, [backendOnline, startPolling, toast])

  const handlePause = useCallback((id:string) => {
    setDownloads(prev=>prev.map(d=>d.download_id===id?{...d,status:d.status==='paused'?'downloading':'paused'}:d))
  }, [])

  const handleCancel = useCallback(async (id:string) => {
    if (backendOnline) { try { await api.download.cancel(id) } catch {} }
    const t = pollRefs.current.get(id)
    if (t) { clearInterval(t); pollRefs.current.delete(id) }
    setDownloads(prev=>prev.filter(d=>d.download_id!==id))
  }, [backendOnline])

  const dl = downloads.filter(d=>d.status==='downloading').length
  const done = downloads.filter(d=>d.status==='completed').length
  const fail = downloads.filter(d=>d.status==='failed').length
  const q = downloads.filter(d=>d.status==='queued').length

  return (
    <div className="flex h-screen bg-[#080b12] overflow-hidden">
      <Sidebar activeSection={section} onNavigate={setSection}
        downloading={dl} completed={done} failed={fail} queued={q}/>

      <div className="flex-1 flex flex-col min-w-0 overflow-hidden">
        <Header backendOnline={backendOnline}/>
        <main className="flex-1 overflow-y-auto p-4 lg:p-5">
          <div className="flex gap-5 max-w-[1400px]">
            <div className="flex-1 min-w-0 flex flex-col gap-4">
              <Scanner onScanStarted={handleScanStarted} disabled={false}/>
              <StatsCards {...stats}/>
              <ActiveDownloads downloads={downloads} onPause={handlePause} onCancel={handleCancel} onViewAll={()=>setSection('downloading')}/>
            </div>
            <div className="w-[256px] flex-shrink-0 hidden xl:block">
              <SystemStatusPanel gpuUsage={42} cpuUsage={28} memUsed={6.2} memTotal={15.9}/>
            </div>
          </div>
        </main>
      </div>

      {scanModal&&(
        <ScanResultsModal scanId={scanModal.scanId} url={scanModal.url}
          onClose={()=>setScanModal(null)} onDownload={handleDownload}/>
      )}
    </div>
  )
}
