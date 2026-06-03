'use client'
import { useState } from 'react'
import { LayoutDashboard, Sparkles, Globe, Rss, History, Download, CheckCircle2,
  XCircle, ListOrdered, Video, Music, ListMusic, Settings, Wrench, Activity,
  ChevronLeft, ChevronRight, Zap } from 'lucide-react'
import { cn } from '@/lib/utils'

interface NavItem { icon: React.ElementType; label: string; id: string; badge?: number; badgeColor?: string }

const DISCOVER:NavItem[] = [
  {icon:Sparkles,label:'Smart Scan',id:'smart-scan'},
  {icon:Globe,label:'Browse Sites',id:'browse'},
  {icon:Rss,label:'Subscriptions',id:'subscriptions'},
  {icon:History,label:'History',id:'history'},
]
const LIBRARY:NavItem[] = [
  {icon:Video,label:'Videos',id:'videos'},
  {icon:Music,label:'Audios',id:'audios'},
  {icon:ListMusic,label:'Playlists',id:'playlists'},
]
const SYSTEM:NavItem[] = [
  {icon:Settings,label:'Settings',id:'settings'},
  {icon:Wrench,label:'Tools',id:'tools'},
  {icon:Activity,label:'Diagnostics',id:'diagnostics'},
]

interface Props { activeSection:string; onNavigate:(id:string)=>void; downloading:number; completed:number; failed:number; queued:number }

export default function Sidebar({ activeSection, onNavigate, downloading, completed, failed, queued }:Props) {
  const [collapsed, setCollapsed] = useState(false)

  const DOWNLOADS:NavItem[] = [
    {icon:Download,label:'Downloading',id:'downloading',badge:downloading||undefined,badgeColor:'#4f8ef7'},
    {icon:CheckCircle2,label:'Completed',id:'completed',badge:completed||undefined,badgeColor:'#10b981'},
    {icon:XCircle,label:'Failed',id:'failed',badge:failed||undefined,badgeColor:'#ef4444'},
    {icon:ListOrdered,label:'Queue',id:'queue',badge:queued||undefined,badgeColor:'#f97316'},
  ]

  return (
    <aside className={cn('flex flex-col h-full border-r transition-all duration-300 ease-in-out relative flex-shrink-0 bg-[#090d18] border-[#161e35]',
      collapsed?'w-[56px]':'w-[216px]')}>
      {/* Logo */}
      <div className={cn('flex items-center border-b border-[#161e35] transition-all duration-300',
        collapsed?'px-3 py-4 justify-center':'px-4 py-4 gap-3')}>
        <div className="w-7 h-7 rounded-lg flex items-center justify-center flex-shrink-0 glow-pulse"
          style={{background:'linear-gradient(135deg,#4f8ef7,#8b5cf6)'}}>
          <Zap className="w-3.5 h-3.5 text-white" />
        </div>
        {!collapsed&&(
          <div>
            <div className="text-aura font-bold text-base leading-none tracking-wide">AURA</div>
            <div className="text-[9px] text-[#3a4560] mt-0.5 tracking-wider">MEDIA DOWNLOADER</div>
          </div>
        )}
      </div>

      {/* Collapse btn */}
      <button onClick={()=>setCollapsed(!collapsed)}
        className="absolute -right-3 top-[54px] w-6 h-6 rounded-full bg-[#161e35] border border-[#1c2840] flex items-center justify-center text-[#6a7a9a] hover:text-white hover:bg-[#1c2840] transition-all z-10 shadow-lg">
        {collapsed?<ChevronRight className="w-3 h-3"/>:<ChevronLeft className="w-3 h-3"/>}
      </button>

      {/* Nav */}
      <nav className="flex-1 py-3 overflow-y-auto overflow-x-hidden">
        <Btn icon={LayoutDashboard} label="Dashboard" id="dashboard" active={activeSection==='dashboard'} collapsed={collapsed} onClick={onNavigate}/>
        <Sep label="DISCOVER" collapsed={collapsed}/>
        {DISCOVER.map(i=><Btn key={i.id} {...i} active={activeSection===i.id} collapsed={collapsed} onClick={onNavigate}/>)}
        <Sep label="DOWNLOADS" collapsed={collapsed}/>
        {DOWNLOADS.map(i=><Btn key={i.id} {...i} active={activeSection===i.id} collapsed={collapsed} onClick={onNavigate}/>)}
        <Sep label="LIBRARY" collapsed={collapsed}/>
        {LIBRARY.map(i=><Btn key={i.id} {...i} active={activeSection===i.id} collapsed={collapsed} onClick={onNavigate}/>)}
        <Sep label="SYSTEM" collapsed={collapsed}/>
        {SYSTEM.map(i=><Btn key={i.id} {...i} active={activeSection===i.id} collapsed={collapsed} onClick={onNavigate}/>)}
      </nav>

      {/* Footer */}
      <div className={cn('border-t border-[#161e35] px-3 py-3 flex items-center gap-2.5',collapsed&&'justify-center')}>
        <div className="w-7 h-7 rounded-full flex-shrink-0 flex items-center justify-center"
          style={{background:'linear-gradient(135deg,#4f8ef7,#8b5cf6)'}}>
          <Zap className="w-3 h-3 text-white"/>
        </div>
        {!collapsed&&(
          <div className="min-w-0">
            <div className="text-[11px] font-semibold text-[#c0d0f0] truncate">AURA Engine</div>
            <div className="flex items-center gap-1.5 mt-0.5">
              <span className="w-1.5 h-1.5 rounded-full bg-[#10b981] dot-pulse"/>
              <span className="text-[9px] text-[#10b981] font-medium">Online</span>
              <span className="text-[9px] text-[#3a4560] ml-0.5">v1.0.0</span>
            </div>
          </div>
        )}
      </div>
    </aside>
  )
}

function Sep({label,collapsed}:{label:string;collapsed:boolean}) {
  if(collapsed) return <div className="my-1.5 mx-3 border-t border-[#161e35]"/>
  return <div className="px-4 pt-3.5 pb-1"><span className="text-[9px] font-bold tracking-[0.15em] text-[#2a3550]">{label}</span></div>
}

function Btn({icon:Icon,label,id,active,collapsed,onClick,badge,badgeColor='#4f8ef7'}:NavItem&{active:boolean;collapsed:boolean;onClick:(id:string)=>void}) {
  return (
    <button onClick={()=>onClick(id)}
      title={collapsed?label:undefined}
      className={cn('w-full flex items-center gap-2.5 py-2 my-0.5 rounded-lg text-xs font-medium transition-all duration-150 nav-item group relative',
        collapsed?'justify-center px-0 mx-2 w-10':'px-3 mx-1.5 w-[calc(100%-12px)]',
        active?'bg-[rgba(79,142,247,0.14)] text-[#4f8ef7]':'text-[#4a5a7a] hover:text-[#90a8d0] hover:bg-[rgba(255,255,255,0.04)]'
      )}
      style={active&&!collapsed?{borderLeft:'2px solid #4f8ef7',paddingLeft:'10px'}:{}}>
      <Icon className="w-3.5 h-3.5 flex-shrink-0"/>
      {!collapsed&&<>
        <span className="flex-1 text-left">{label}</span>
        {badge!==undefined&&<span className="text-[9px] font-bold px-1.5 py-0.5 rounded-full" style={{background:`${badgeColor}22`,color:badgeColor}}>{badge}</span>}
      </>}
      {collapsed&&badge!==undefined&&(
        <span className="absolute -top-0.5 -right-0.5 w-3.5 h-3.5 rounded-full text-[8px] font-bold flex items-center justify-center text-white" style={{background:badgeColor}}>{badge}</span>
      )}
    </button>
  )
}
