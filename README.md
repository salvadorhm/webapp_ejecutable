# Demo de una aplicación web ejecutable

## 1. Dependencias

Crear el entorno virtual e instalar las dependencias:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 2. Empaquetar

```bash
python -m nuitka --onefile \
  --assume-yes-for-downloads \
  --output-filename=app.bin \
  --follow-imports \
  --include-package=mvc \
  --include-package=web \
  --include-data-dir=mvc/views=mvc/views \
  --include-data-dir=static=static \
  app.py
```

En macOS el ejecutable generado será `app.bin`. En Windows use `--output-filename=app.exe`.

El comando produce un único ejecutable portable. Las plantillas HTML y los
archivos estáticos se incluyen dentro del binario y se extraen temporalmente
al ejecutarlo.

## 3. Ejecutar

```bash
./app.bin
```

Abra `http://0.0.0.0:8080/`. Para detener el servidor use `Ctrl+C`.
