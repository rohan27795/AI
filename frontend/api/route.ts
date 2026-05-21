export async function POST(request: Request) {
  const body = await request.json();
  // Forward to backend services
  return Response.json({ message: 'Forwarded to backend', body });
}