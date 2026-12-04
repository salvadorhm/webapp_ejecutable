# Demo de una aplicación web ejecutable

## 1. Librerías

Instalación de las librerías necesarias para crear la aplicación web y empaquetarlo.

````python
pip install web.py nuikta
````

## 2. Empaquetar

````bash
python -m nuitka --onefile app.py  
````


python -m nuitka --onefile \
  --follow-imports \
  --include-module=app \
  --include-package=web \
  --include-data-dir=mvc/views=mvc/views \
  --include-data-dir=mvc/controllers=mvc/controllers \
  --include-data-dir=mvc/models=mvc/models \
  --include-data-dir=static=static \
  app.py
