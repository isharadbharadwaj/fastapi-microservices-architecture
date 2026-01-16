from fastapi import FastAPI, Request, Response
import httpx
import os

AUTH_URL = os.getenv("AUTH_URL", "http://auth:8001")
PRODUCT_URL = os.getenv("PRODUCT_URL", "http://product:8002")
ORDER_URL = os.getenv("ORDER_URL", "http://order:8003")

app = FastAPI(title="API Gateway")

@app.api_route(
    "/auth/{path:path}",
    methods=["GET", "POST", "PUT", "DELETE", "PATCH"],
    include_in_schema=False,
)
async def proxy_auth(path: str, request: Request):
    """Proxy requests to the auth service."""
    headers = {k: v for k, v in request.headers.items() 
               if k.lower() not in ['host', 'content-length', 'connection', 'accept-encoding']}
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            resp = await client.request(
                request.method,
                f"{AUTH_URL}/{path}",
                headers=headers,
                content=await request.body(),
            )
        except httpx.RequestError as e:
            return Response(
                content=f'{{"error": "Service unavailable: {str(e)}"}}',
                status_code=503,
                media_type="application/json"
            )
    
    response_headers = {k: v for k, v in resp.headers.items() 
                       if k.lower() not in ['content-length', 'connection', 'transfer-encoding']}
    
    return Response(
        content=resp.content,
        status_code=resp.status_code,
        headers=response_headers,
    )

@app.api_route(
    "/products/{path:path}",
    methods=["GET", "POST", "PUT", "DELETE", "PATCH"],
    include_in_schema=False,
)
async def proxy_products(path: str, request: Request):
    """Proxy requests to the product service."""
    headers = {k: v for k, v in request.headers.items() 
               if k.lower() not in ['host', 'content-length', 'connection', 'accept-encoding']}
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            resp = await client.request(
                request.method,
                f"{PRODUCT_URL}/{path}",
                headers=headers,
                content=await request.body(),
            )
        except httpx.RequestError as e:
            return Response(
                content=f'{{"error": "Service unavailable: {str(e)}"}}',
                status_code=503,
                media_type="application/json"
            )
    
    response_headers = {k: v for k, v in resp.headers.items() 
                       if k.lower() not in ['content-length', 'connection', 'transfer-encoding']}
    
    return Response(
        content=resp.content,
        status_code=resp.status_code,
        headers=response_headers,
    )

@app.api_route(
    "/orders/{path:path}",
    methods=["GET", "POST", "PUT", "DELETE", "PATCH"],
    include_in_schema=False,
)
async def proxy_orders(path: str, request: Request):
    """Proxy requests to the order service."""
    headers = {k: v for k, v in request.headers.items() 
               if k.lower() not in ['host', 'content-length', 'connection', 'accept-encoding']}
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            resp = await client.request(
                request.method,
                f"{ORDER_URL}/{path}",
                headers=headers,
                content=await request.body(),
            )
        except httpx.RequestError as e:
            return Response(
                content=f'{{"error": "Service unavailable: {str(e)}"}}',
                status_code=503,
                media_type="application/json"
            )
    
    response_headers = {k: v for k, v in resp.headers.items() 
                       if k.lower() not in ['content-length', 'connection', 'transfer-encoding']}
    
    return Response(
        content=resp.content,
        status_code=resp.status_code,
        headers=response_headers,
    )

@app.get("/")
def root():
    """Root endpoint for API gateway."""
    return {"gateway": "ok"}
