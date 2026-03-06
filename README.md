# Calculadora Ganadera

Aplicacion web en Flask para estimar la rentabilidad diaria de una operacion lechera.

Permite ingresar:
- Numero de vacas en ordeno
- Litros promedio por vaca al dia
- Precio por litro (COP)
- Gastos diarios (COP)

Y calcula:
- Produccion total diaria
- Ingresos brutos diarios
- Ganancia neta diaria

## Tecnologias
- Python 3
- Flask
- HTML/CSS (Jinja2 para renderizado de plantilla)

## Estructura del proyecto
- `app.py`: logica principal de la aplicacion Flask y validaciones
- `templates/index.html`: interfaz web del formulario y resultados
- `requirements.txt`: dependencias de Python

## Instalacion
1. Abre terminal en la carpeta del proyecto.
2. (Opcional) Crea y activa un entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Instala dependencias:

```powershell
pip install -r requirements.txt
```

## Ejecucion

```powershell
python app.py
```

Abre en el navegador:
- `http://127.0.0.1:5000`

## Notas
- La app esta en modo `debug=True` para desarrollo local.
- Cambia `app.secret_key` por una clave segura antes de produccion.
