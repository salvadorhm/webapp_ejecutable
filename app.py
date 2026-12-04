import web

from mvc.controllers.index import Index

web.config.debug = False

urls =(
    "/",Index,
)

app = web.application(urls, globals(), autoreload=False)

if __name__ == "__main__":
    app.run()
