import type { Metadata } from 'next'
import './globals.css'
import { SnackbarProvider } from '@/components/Snackbar'

export const metadata: Metadata = {
  title: 'AURA Media Downloader',
  description: 'Intelligent. Fast. Accurate. Built for every platform.',
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <SnackbarProvider>{children}</SnackbarProvider>
      </body>
    </html>
  )
}
