from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse, StreamingResponse
import os, asyncio

ROOT = os.path.abspath("./www/")
WATCHERS = []

LIVE_SCRIPT = """
<script>
const evt = new EventSource("/events");
evt.onmessage = e => { if (e.data === "reload") location.reload(); };
console.log("%c🔁 Live Preview conectado", "color: lime;");
</script>
"""

# --- Watchdog simples para detectar mudanças nos HTMLs ---
async def watch_files():
    mtimes = {}
    while True:
        await asyncio.sleep(1)
        changed = False
        for dirpath, _, files in os.walk(ROOT):
            for f in files:
                if not f.endswith(".html"): 
                    continue
                fp = os.path.join(dirpath, f)
                try:
                    mtime = os.path.getmtime(fp)
                except FileNotFoundError:
                    continue
                if fp not in mtimes:
                    mtimes[fp] = mtime
                elif mtime != mtimes[fp]:
                    mtimes[fp] = mtime
                    changed = True
        if changed:
            for q in WATCHERS:
                await q.put("reload")

# --- Lifespan do FastAPI ---
@asynccontextmanager
async def lifespan(app: FastAPI):
    task = asyncio.create_task(watch_files())
    yield
    task.cancel()

app = FastAPI(lifespan=lifespan)

# --- SSE: envia eventos de recarregamento ---
@app.get("/events")
async def events():
    async def event_stream():
        q = asyncio.Queue()
        WATCHERS.append(q)
        try:
            while True:
                msg = await q.get()
                yield f"data: {msg}\n\n"
        finally:
            WATCHERS.remove(q)
    return StreamingResponse(event_stream(), media_type="text/event-stream")

# --- Servir HTML e injetar script ---
@app.get("/{full_path:path}")
async def serve_html(full_path: str):
    file_path = os.path.join(ROOT, full_path or "index.html")
    if os.path.isdir(file_path):
        file_path = os.path.join(file_path, "index.html")

    if not os.path.exists(file_path):
        return HTMLResponse("<h1>404 - Arquivo não encontrado</h1>", status_code=404)

    if file_path.endswith(".html"):
        with open(file_path, "r", encoding="utf-8") as f:
            html = f.read()
        # injeta o script antes do fechamento do body ou no final
        if "</body>" in html:
            html = html.replace("</body>", LIVE_SCRIPT + "</body>")
        else:
            html += LIVE_SCRIPT
        return HTMLResponse(html)

    # qualquer outro tipo de arquivo é servido diretamente
    return FileResponse(file_path)

# --- Execução direta ---
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
