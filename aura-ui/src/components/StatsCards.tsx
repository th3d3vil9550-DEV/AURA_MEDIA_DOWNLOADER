'use client'
import { useEffect, useState } from 'react'
import { Download, HardDrive, TrendingUp, Clock, TrendingDown } from 'lucide-react'
import { formatBytes, formatTimeSaved } from '@/lib/utils'

interface Props {
  totalDownloads:number; totalSizeBytes:number; successRate:number;
  timeSavedSeconds:number; weeklyChange:{downloads:number;size:number;successRate:number;timeSaved:number}
}

function AnimNum({ target, format }: { target: number; format: (n:number)=>string }) {
  const [val, setVal] = useState(0)
  useEffect(() => {
    let start = 0; const dur = 1400; const step = 16
    const inc = target / (dur/step)
    const t = setInterval(() => {
      start = Math.min(start+inc, target)
      setVal(start)
      if (start>=target) clearInterval(t)
    }, step)
    return () => clearInterval(t)
  }, [target])
  return <>{format(val)}</>
}

export default function StatsCards({ totalDownloads, totalSizeBytes, successRate, timeSavedSeconds, weeklyChange }:Props) {
  const cards = [
    { label:'Total Downloads', value:totalDownloads, format:(n:number)=>Math.round(n).toLocaleString(),
      icon:Download, iconBg:'linear-gradient(135deg,#1e3a7a,#2a4a9a)', iconColor:'#4f8ef7', change:weeklyChange.downloads },
    { label:'Total Size', value:totalSizeBytes, format:formatBytes,
      icon:HardDrive, iconBg:'linear-gradient(135deg,#0d4a4a,#0a5a5a)', iconColor:'#22d3ee', change:weeklyChange.size },
    { label:'Success Rate', value:successRate, format:(n:number)=>`${Math.min(n,100).toFixed(1)}%`,
      icon:TrendingUp, iconBg:'linear-gradient(135deg,#0d4a2a,#0a5a35)', iconColor:'#10b981', change:weeklyChange.successRate },
    { label:'Time Saved', value:timeSavedSeconds, format:(n:number)=>formatTimeSaved(n),
      icon:Clock, iconBg:'linear-gradient(135deg,#4a2a0a,#5a3a0a)', iconColor:'#f97316', change:weeklyChange.timeSaved },
  ]

  return (
    <div className="grid grid-cols-2 xl:grid-cols-4 gap-3">
      {cards.map((c,i) => {
        const Icon = c.icon; const pos = c.change>=0
        return (
          <div key={c.label} className={`bg-[#0f1525] border border-[#161e35] rounded-xl p-4 card-lift cursor-default fade-up delay-${i+1}`}>
            <div className="flex items-start justify-between mb-3">
              <p className="text-[#4a5a7a] text-[11px] font-medium">{c.label}</p>
              <div className="w-8 h-8 rounded-full flex items-center justify-center flex-shrink-0" style={{background:c.iconBg}}>
                <Icon className="w-3.5 h-3.5" style={{color:c.iconColor}}/>
              </div>
            </div>
            <p className="text-xl font-bold text-[#e2eaf8] tabular-nums">
              <AnimNum target={c.value} format={c.format}/>
            </p>
            <div className="flex items-center gap-1 mt-2">
              {pos?<TrendingUp className="w-3 h-3 text-[#10b981]"/>:<TrendingDown className="w-3 h-3 text-[#ef4444]"/>}
              <span className={`text-[11px] font-semibold ${pos?'text-[#10b981]':'text-[#ef4444]'}`}>
                {pos?'+':''}{c.change.toFixed(1)}%
              </span>
              <span className="text-[#3a4560] text-[10px]">this week</span>
            </div>
          </div>
        )
      })}
    </div>
  )
}
