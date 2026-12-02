from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware
import edge_tts

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
@app.get("/{path:path}")
async def tts(text: str = "", voice: str = "zh-HK-HiuMaanNeural", rate: str = "-10%"):
    if not text.strip():
        return Response(content="Missing text", status_code=400)
    communicate = edge_tts.Communicate(text, voice=voice, rate=rate)
    audio_bytes = b""
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_bytes += chunk["data"]
    return Response(content=audio_bytes, media_type="audio/mpeg")
