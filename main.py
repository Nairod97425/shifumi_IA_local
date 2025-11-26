from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse

app = FastAPI(
    title="Shifumi AI Local",
    description="Serveur de distribution pour l'IA Edge Computing",
    version="1.0.0"
)

# Servir les fichiers statiques (HTML, JS, CSS)
app.mount("/app", StaticFiles(directory="static", html=True), name="static")

@app.get("/")
async def root():
    # Redirection automatique vers l'app
    return RedirectResponse(url="/app/index.html")

if __name__ == "__main__":
    import uvicorn
    print("🚀 Serveur démarré : http://127.0.0.1:8000")
    uvicorn.run(app, host="127.0.0.1", port=8000)