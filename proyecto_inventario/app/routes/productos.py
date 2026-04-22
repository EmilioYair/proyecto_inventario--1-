from fastapi import APIRouter, Path, Query
from uuid import UUID 
from app.models.producto import ProductCreate, ProductUpdate, OneProductOut, ProductListOut
from app.services.productos_service import list_products, get_product, create_producto, update_product, delete_product

router = APIRouter(prefix = "/productos")
# Mostrar un listado de varios productos max 500 por default 100
# http://localhost:8000/products?limit=20&offset=0
# http://localhost:8000/products?limit=20&offset=-10
# http://localhost:8000/products?limit=20&offset=abc
# Limit es el numero de registros que va a mostrar
# Offset es en que registro va a comenzar

@router.get("/", response_model = ProductListOut, name = "listar_productos")
def inicio(
    limit:int = Query(100, ge = 1, le = 500),
    offset:int = Query(0, ge = 0)
):
    return list_products(limit, offset)

# Mostrar un solo producto
@router.get("/{product_id}", response_model = OneProductOut, name = "obtener_producto")
def api_get_product(
    product_id:UUID = Path(...)
    ):
    return get_product(product_id)

@router.post(
    "/",
    response_model = ProductCreate,
    name = "crear_producto" 
)
def api_create_producto(body:ProductCreate):
    # Guardamos la respuesta del servicio en una variable
    resultado = create_producto(body.model_dump())
    
    # Extraemos solo el contenido de 'item' para que coincida con el response_model
    return resultado["item"]

@router.put(
    "/{product_id}",
    response_model = ProductUpdate,
    name = "actualizar_producto"
)
@router.put("/{product_id}") 
def api_update_product(product_id: str, body: ProductUpdate):
    resultado = update_product(product_id, body.model_dump(exclude_none=True))
    
    if isinstance(resultado, dict) and "item" in resultado:
        return resultado["item"]
    
    return resultado

@router.delete(
    "/{product_id}", 
    name = "eliminar_producto"
)
def api_delete_product(product_id: UUID):
    return delete_product(product_id)