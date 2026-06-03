'use client'
import { useState } from 'react'
import { Pause, X, Play, ArrowRight, ChevronDown, ChevronUp, FolderOpen } from 'lucide-react'
import { DownloadTask } from '@/types'
import { formatBytes, formatETA, getPlatformColor, getPlatformIcon, cn } from '@/lib/utils'
import { useToast } from './Snackbar'

interface Props { downloads:DownloadTask[]; onPause:(id:string)=>void; onCancel:(id:string)=>void; onViewAll:()=>void }

export default function ActiveDownloads({ downloads, onPause, onCancel, onViewAll }:Props) {
  const active = downloads.filter(d=>d.status==='downloading'||d.status==='queued'||d.status==='paused')
  const { toast } = useToast()

  return (
    <div className="bg-[#0f1525] border border-[#161e35] rounded-2xl overflow-hidden fade-up delay-3">
      <div className="flex items-center justify-between px-5 py-3.5 border-b border-[#161e35]">
        <div className="flex items-center gap-2">
          <h2 className="text-sm font-semibold text-[#e2eaf8]">Active Downloads</h2>
          {active.length>0&&<span className="text-[10px] font-bold px-1.5 py-0.5 rounded-full bg-[#4f8ef720] text-[#4f8ef7]">{active.length}</span>}
        </div>
        <button onClick={onViewAll} className="flex items-center gap-1 text-[11px] text-[#4f8ef7] hover:text-[#7aa8ff] transition-colors group btn-press">
          View All <ArrowRight className="w-3 h-3 group-hover:translate-x-0.5 transition-transform"/>
        </button>
      </div>

      {active.length===0?(
        <div className="py-14 text-center">
          <div className="w-12 h-12 rounded-full bg-[#0d1220] border border-[#161e35] flex items-center justify-center mx-auto mb-3">
            <FolderOpen className="w-5 h-5 text-[#2a3550]"/>
          </div>
          <p className="text-[#3a4560] text-sm">No active downloads</p>
          <p className="text-[#2a3550] text-xs mt-1">Paste a URL above and hit Scan</p>
        </div>
      ):(
        <div className="divide-y divide-[#0c1020]">
          {active.map(task=><DownloadRow key={task.download_id} task={task} onPause={onPause} onCancel={onCancel}/>)}
        </div>
      )}
    </div>
  )
}

function DownloadRow({ task, onPause, onCancel }:{task:DownloadTask;onPause:(id:string)=>void;onCancel:(id:string)=>void}) {
  const { toast } = useToast()
  const [hovered, setHovered] = useState(false)
  const platform = task.platform||'Unknown'
  const color = getPlatformColor(platform)
  const icon = getPlatformIcon(platform)
  const eta = task.total_bytes>0&&task.speed_bytes_per_second>0
    ? Math.round((task.total_bytes-task.downloaded_bytes)/task.speed_bytes_per_second) : null

  const statusColor = task.status==='paused'?'#f97316':task.status==='queued'?'#6a7a9a':'#4f8ef7'

  return (
    <div className="flex items-center gap-3 px-5 py-3.5 hover:bg-[#0a0f1c] transition-all duration-200 group"
      onMouseEnter={()=>setHovered(true)} onMouseLeave={()=>setHovered(false)}>

      {/* Platform icon */}
      <div className="w-11 h-9 rounded-lg flex items-center justify-center text-sm font-bold flex-shrink-0 overflow-hidden relative"
        style={{background:`linear-gradient(135deg,${color}22,${color}11)`,border:`1px solid ${color}33`}}>
        {task.thumbnail
          ?<img src={task.thumbnail} alt="" className="w-full h-full object-cover rounded-lg"/>
          :<span style={{color}}>{icon}</span>}
      </div>

      {/* Info + progress */}
      <div className="flex-1 min-w-0">
        <div className="flex items-center gap-2 mb-1">
          <p className="text-[12px] font-medium text-[#c0d0f0] truncate">{task.title||'Downloading...'}</p>
        </div>
        <p className="text-[10px] text-[#4a5a7a] mb-1.5">
          <span style={{color}} className="font-medium">{platform}</span>
          {task.resolution&&<> · {task.resolution}</>}
          {task.total_bytes>0&&<> · {formatBytes(task.total_bytes)}</>}
          {task.status==='queued'&&<> · <span className="text-[#f97316]">Queued</span></>}
          {task.status==='paused'&&<> · <span className="text-[#f97316]">Paused</span></>}
        </p>
        {/* Progress bar */}
        <div className="flex items-center gap-2">
          <div className="flex-1 h-1.5 bg-[#0d1220] rounded-full overflow-hidden">
            <div className={cn('h-full rounded-full transition-all duration-700',
              task.status==='downloading'?'progress-bar':task.status==='paused'?'bg-[#f97316]':'bg-[#2a3550]')}
              style={{width:`${task.progress}%`}}/>
          </div>
          <span className="text-[10px] font-semibold tabular-nums" style={{color:statusColor}}>
            {task.progress.toFixed(0)}%
          </span>
        </div>
      </div>

      {/* Speed / ETA */}
      <div className="text-right flex-shrink-0 min-w-[80px]">
        {task.speed_bytes_per_second>0&&(
          <p className="text-[11px] text-[#4f8ef7] font-semibold">{formatBytes(task.speed_bytes_per_second)}/s</p>
        )}
        {eta!==null&&(
          <p className="text-[10px] text-[#4a5a7a] mt-0.5">{formatETA(eta)}</p>
        )}
        {task.downloaded_bytes>0&&(
          <p className="text-[9px] text-[#2a3550] mt-0.5">{formatBytes(task.downloaded_bytes)}</p>
        )}
      </div>

      {/* Actions */}
      <div className={`flex items-center gap-1 flex-shrink-0 transition-opacity ${hovered?'opacity-100':'opacity-0 group-hover:opacity-100'}`}>
        <button onClick={()=>{ onPause(task.download_id); toast(task.status==='paused'?'Download resumed':'Download paused','info',task.title) }}
          className="tooltip-wrap w-7 h-7 rounded-lg flex items-center justify-center text-[#4a5a7a] hover:text-[#c0d0f0] hover:bg-[#161e35] transition-all btn-press">
          {task.status==='paused'?<Play className="w-3 h-3"/>:<Pause className="w-3 h-3"/>}
          <span className="tooltip">{task.status==='paused'?'Resume':'Pause'}</span>
        </button>
        <button onClick={()=>{ onCancel(task.download_id); toast('Download cancelled','warning',task.title) }}
          className="tooltip-wrap w-7 h-7 rounded-lg flex items-center justify-center text-[#4a5a7a] hover:text-[#ef4444] hover:bg-[#ef444418] transition-all btn-press">
          <X className="w-3 h-3"/>
          <span className="tooltip">Cancel</span>
        </button>
      </div>
    </div>
  )
}
