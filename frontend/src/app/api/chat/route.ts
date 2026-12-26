export async function POST(request: Request) {
  const body = await request.json();

  return Response.json({
    message: "Chat route placeholder",
    input: body,
  });
}
