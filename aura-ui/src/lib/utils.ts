export function cn(...c: (string|undefined|null|false)[]) { return c.filter(Boolean).join(' ') }

export function formatBytes(b: number): string {
  if (!b) return '0 B'
  const k=1024, s=['B','KB','MB','GB','TB'], i=Math.floor(Math.log(b)/Math.log(k))
  return `${parseFloat((b/k**i).toFixed(2))} ${s[i]}`
}
export function formatETA(sec: number): string {
  const p=(n:number)=>String(n).padStart(2,'0')
  const h=Math.floor(sec/3600),m=Math.floor((sec%3600)/60),s=Math.floor(sec%60)
  return h>0?`${p(h)}:${p(m)}:${p(s)}`:`${p(m)}:${p(s)}`
}
export function formatTimeSaved(sec: number): string {
  const h=Math.floor(sec/3600),m=Math.floor((sec%3600)/60)
  return `${h}h ${m}m`
}
export function getPlatformFromUrl(url: string): string {
  try {
    const h=new URL(url).hostname.toLowerCase()
    if(h.includes('youtube')||h.includes('youtu.be')) return 'YouTube'
    if(h.includes('instagram')) return 'Instagram'
    if(h.includes('tiktok')) return 'TikTok'
    if(h.includes('twitter')||h.includes('x.com')) return 'X (Twitter)'
    if(h.includes('facebook')||h.includes('fb.')) return 'Facebook'
    if(h.includes('vimeo')) return 'Vimeo'
    if(h.includes('twitch')) return 'Twitch'
    if(h.includes('reddit')) return 'Reddit'
    if(h.includes('dailymotion')) return 'Dailymotion'
    return h.replace('www.','')
  } catch { return 'Unknown' }
}
export function getPlatformColor(p: string): string {
  const m:Record<string,string>={YouTube:'#ff0000',Instagram:'#e1306c',TikTok:'#69c9d0','X (Twitter)':'#1da1f2',Facebook:'#1877f2',Vimeo:'#1ab7ea',Twitch:'#9146ff'}
  return m[p]||'#4f8ef7'
}
export function getPlatformIcon(p: string): string {
  const m:Record<string,string>={YouTube:'▶',Instagram:'◈',TikTok:'♪','X (Twitter)':'✕',Facebook:'f',Vimeo:'◉',Twitch:'◆',Reddit:'◎'}
  return m[p]||'▸'
}
export function truncate(s:string,n:number){return s.length>n?s.slice(0,n)+'…':s}
