export interface MediaAsset {
  url: string; source: string; media_type: string; confidence: number;
  title?: string; mime_type?: string; file_size?: number; duration?: number;
  width?: number; height?: number; thumbnail?: string; downloadable: boolean; verified: boolean;
}
export interface ScanResult {
  scan_id: string; url: string; status: 'scanning'|'completed'|'failed';
  media_assets: MediaAsset[]; confidence: number;
  statistics: { media_count: number; skill_count: number; successful_skills: number; };
}
export interface DownloadTask {
  download_id: string; media_url: string; output_path: string;
  status: 'queued'|'downloading'|'completed'|'failed'|'cancelled'|'paused';
  progress: number; downloaded_bytes: number; total_bytes: number;
  speed_bytes_per_second: number; created_at: string;
  started_at?: string; completed_at?: string; error?: string;
  title?: string; platform?: string; resolution?: string; thumbnail?: string;
}
export type SnackType = 'success'|'error'|'info'|'warning';
export interface Snack { id: string; type: SnackType; message: string; detail?: string; }
export interface SystemStatus { downloader: boolean; browser: boolean; ffmpeg: boolean; database: boolean; gpu: boolean; }
