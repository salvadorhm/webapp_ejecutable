import os
from pathlib import Path

import web

from mvc.controllers.index import Index

web.config.debug = False

BASE_DIR = Path(__file__).resolve().parent
os.chdir(BASE_DIR)

urls =(
    "/",Index,
)

app = web.application(urls, globals(), autoreload=False)

if __name__ == "__main__":
    app.run()
