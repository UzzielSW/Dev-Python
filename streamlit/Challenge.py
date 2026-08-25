from starlette.responses import JSONResponse
from starlette.routing import Route
from streamlit.web.server.starlette import App


async def health(request):
    return JSONResponse({"status": "ok"})

app = App("main.py", routes=[Route("/health", health)])
