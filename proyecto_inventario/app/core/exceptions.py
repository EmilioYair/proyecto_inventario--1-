from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

MENSAJES_ERROR = {
    "multiplicacion1_1_10": {
        "num1": {
            "less_than_equal": "El primer parametro debe ser menor o igual a 10",
            "greater_than_equal": "El primer parametro debe ser mayor o igual a 1",
            "int_parsing": "El primer parametro debe ser un numero",
            "missing": "El primer parametro es requerido"
        },
        "num2": {
            "less_than_equal": "El segundo parametro debe ser menor o igual a 10",
            "greater_than_equal": "El segundo parametro debe ser mayor o igual a 1",
            "int_parsing": "El segundo parametro debe ser un numero",
            "missing": "El segundo parametro es requerido"
        }
    }
}

async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errores = []

    ruta_obj = request.scope.get("route")
    ruta_name = getattr(ruta_obj, "name", "")

    for error in exc.errors():
        parametro = error["loc"][-1]
        tipo = error["type"]

        ruta_dicc = MENSAJES_ERROR.get(ruta_name, {})
        parametro_dicc = ruta_dicc.get(parametro, {})
        mensaje_dicc = parametro_dicc.get(tipo, f"Error de parametro {parametro}")

        errores.append(mensaje_dicc)

    return JSONResponse(
        status_code=422,
        content={
            "details": errores
        }
    )