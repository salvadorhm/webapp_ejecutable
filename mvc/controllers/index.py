import os
import web

# Calcula la ruta real dentro de la carpeta temporal de Nuitka
BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)
VIEWS_DIR = os.path.join(BASE_DIR, "mvc", "views")

render = web.template.render(VIEWS_DIR, base="template")

class Index:

    def __init__(self) -> None:
        pass

    def GET(self):
        return render.index() # type: ignore
