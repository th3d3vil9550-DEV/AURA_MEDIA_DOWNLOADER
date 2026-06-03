'use client'
import { useEffect, useState, useRef } from 'react'
import { AreaChart, Area, ResponsiveContainer } from 'recharts'
import { api } from '@/lib/api'
import { CheckCircle2, XCircle, Cpu, Activity, Zap, Database, Globe, Server } from 'lucide-react'

interface PerfPoint { t: number; v: number }

function Sparkline({ data, color }: { data: PerfPoint[]; color: string }) {
  return (
    <div className="h-9">
      <ResponsiveContainer width="100%" height="100%">
        <AreaChart data={data} margin={{top:0,right:0,bottom:0,left:0}}>
          <defs>
            <linearGradient id={`g${color.replace('#','')}`} x1="0" y1="0" x2="0" y2="1">
              <stop offset="5%" stopColor={color} stopOpacity={0.3}/>
              <stop offset="95%" stopColor={color} stopOpacity={0}/>
            </linearGradient>
          </defs>
          <Area type="monotone" dataKey="v" stroke={color} strokeWidth={1.5}
            fill={`url(#g${color.replace('#','')})`} dot={false} isAnimationActive={false}/>
        </AreaChart>
      </ResponsiveContainer>
    </div>
  )
}

const mkHistory = (base:number) => Array.from({length:24},(_,i)=>({t:i,v:base+Math.sin(i/3)*8+Math.random()*6}))

export default function SystemStatusPanel({ gpuUsage, cpuUsage, memUsed, memTotal }:{gpuUsage:number;cpuUsage:number;memUsed:number;memTotal:number}) {
  const [online, setOnline] = useState(false)
  const [gpuH, setGpuH] = useState<PerfPoint[]>(mkHistory(gpuUsage))
  const [cpuH, setCpuH] = useState<PerfPoint[]>(mkHistory(cpuUsage))
  const [liveGpu, setLiveGpu] = useState(gpuUsage)
  const [liveCpu, setLiveCpu] = useState(cpuUsage)
  const tick = useRef(24)

  useEffect(() => {
    api.health().then(()=>setOnline(true)).catch(()=>setOnline(false))
    const hc = setInterval(()=>api.health().then(()=>setOnline(true)).catch(()=>setOnline(false)),8000)
    return ()=>clearInterval(hc)
  }, [])

  useEffect(() => {
    const t = setInterval(() => {
      tick.current++
      const ng = Math.max(10, Math.min(95, liveGpu + (Math.random()*10-5)))
      const nc = Math.max(5, Math.min(90, liveCpu + (Math.random()*8-4)))
      setLiveGpu(ng); setLiveCpu(nc)
      setGpuH(h=>[...h.slice(1),{t:tick.current,v:ng}])
      setCpuH(h=>[...h.slice(1),{t:tick.current,v:nc}])
    }, 1500)
    return ()=>clearInterval(t)
  }, [liveGpu, liveCpu])

  const statuses = [
    {label:'Downloader Engine',ok:online,icon:Server},
    {label:'Browser Engine',ok:online,icon:Globe},
    {label:'FFmpeg Engine',ok:online,icon:Activity},
    {label:'Database',ok:online,icon:Database},
    {label:'GPU Acceleration',ok:online,icon:Zap},
  ]
  const memPct = memTotal>0?(memUsed/memTotal)*100:39

  const activity = [
    {type:'success',msg:'Downloaded',detail:'Sintel Trailer 4K.mp4',ago:'2m ago'},
    {type:'scan',msg:'Scan Completed',detail:'https://youtu.be/xyz...',ago:'5m ago'},
    {type:'success',msg:'Download Completed',detail:'Nature 8K HDR.mp4',ago:'8m ago'},
    {type:'error',msg:'Download Failed',detail:'Video unavailable',ago:'12m ago'},
  ]

  return (
    <div className="flex flex-col gap-3">
      {/* System Status */}
      <div className="bg-[#0f1525] border border-[#161e35] rounded-2xl p-4 fade-up">
        <div className="flex items-center justify-between mb-3">
          <h3 className="text-xs font-semibold text-[#e2eaf8]">System Status</h3>
          <span className={`flex items-center gap-1.5 text-[9px] font-semibold ${online?'text-[#10b981]':'text-[#ef4444]'}`}>
            <span className={`w-1.5 h-1.5 rounded-full ${online?'bg-[#10b981] dot-pulse':'bg-[#ef4444]'}`}/>
            {online?'All Operational':'Backend Offline'}
          </span>
        </div>
        <div className="space-y-1.5">
          {statuses.map(s=>(
            <div key={s.label} className="flex items-center justify-between group">
              <div className="flex items-center gap-2">
                <s.icon className="w-3 h-3 text-[#3a4560]"/>
                <span className="text-[11px] text-[#5a6a8a]">{s.label}</span>
              </div>
              <div className="flex items-center gap-1.5">
                {s.ok
                  ?<><span className="w-1.5 h-1.5 rounded-full bg-[#10b981] dot-pulse"/><span className="text-[9px] font-medium text-[#10b981]">{s.label==='GPU Acceleration'?'Active':'Online'}</span></>
                  :<><span className="w-1.5 h-1.5 rounded-full bg-[#ef4444]"/><span className="text-[9px] font-medium text-[#ef4444]">Offline</span></>
                }
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Performance */}
      <div className="bg-[#0f1525] border border-[#161e35] rounded-2xl p-4 fade-up delay-1">
        <h3 className="text-xs font-semibold text-[#e2eaf8] mb-3">Performance</h3>

        <div className="mb-3">
          <div className="flex justify-between mb-1">
            <span className="text-[10px] text-[#5a6a8a]">GPU Usage</span>
            <span className="text-[10px] font-bold text-[#e2eaf8]">{liveGpu.toFixed(0)}%</span>
          </div>
          <Sparkline data={gpuH} color="#8b5cf6"/>
        </div>

        <div className="mb-3">
          <div className="flex justify-between mb-1">
            <span className="text-[10px] text-[#5a6a8a]">Memory</span>
            <span className="text-[10px] font-bold text-[#e2eaf8]">{memUsed.toFixed(1)} / {memTotal.toFixed(1)} GB</span>
          </div>
          <div className="h-2 bg-[#0d1220] rounded-full overflow-hidden">
            <div className="h-full rounded-full transition-all duration-1000"
              style={{width:`${memPct}%`,background:'linear-gradient(90deg,#4f8ef7,#22d3ee)'}}/>
          </div>
        </div>

        <div>
          <div className="flex justify-between mb-1">
            <span className="text-[10px] text-[#5a6a8a]">CPU Usage</span>
            <span className="text-[10px] font-bold text-[#e2eaf8]">{liveCpu.toFixed(0)}%</span>
          </div>
          <Sparkline data={cpuH} color="#10b981"/>
        </div>
      </div>

      {/* Recent Activity */}
      <div className="bg-[#0f1525] border border-[#161e35] rounded-2xl p-4 fade-up delay-2">
        <div className="flex items-center justify-between mb-3">
          <h3 className="text-xs font-semibold text-[#e2eaf8]">Recent Activity</h3>
          <button className="text-[10px] text-[#4f8ef7] hover:text-[#7aa8ff] transition-colors">View All →</button>
        </div>
        <div className="space-y-2.5">
          {activity.map((a,i)=>{
            const c=a.type==='success'?'#10b981':a.type==='scan'?'#4f8ef7':'#ef4444'
            const sym=a.type==='success'?'✓':a.type==='scan'?'⊙':'✕'
            return (
              <div key={i} className="flex items-start gap-2.5 group hover:opacity-80 transition-opacity cursor-default">
                <div className="w-5 h-5 rounded-full flex items-center justify-center flex-shrink-0 text-[9px] font-bold"
                  style={{background:`${c}20`,color:c}}>{sym}</div>
                <div className="flex-1 min-w-0">
                  <p className="text-[11px] text-[#8a9ab8] font-medium">{a.msg}</p>
                  <p className="text-[10px] text-[#3a4560] truncate">{a.detail}</p>
                </div>
                <span className="text-[9px] text-[#2a3550] flex-shrink-0">{a.ago}</span>
              </div>
            )
          })}
        </div>
      </div>
    </div>
  )
}
