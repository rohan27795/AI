import './globals.css'

export const metadata = {
  title: 'AI Interviewer Platform',
  description: 'Agentic AI Interviewer & Skill Assessment Platform',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}