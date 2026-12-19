"""FastAPI controllers depend on ProductRepository, not direct SQL queries."""
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Annotated
from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel, Field, StringConstraints
from .repository import ProductRepository, create_repository


class ProductInput(BaseModel):
    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]
    category: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=60)]
    quantity: int = Field(ge=0, le=1000000)
    reorder_level: int = Field(ge=0, le=1000000)
    unit_price_cents: int = Field(ge=0, le=100000000)


def create_app(repository=None):
    repo = repository if repository is not None else create_repository()

    @asynccontextmanager
    async def lifespan(app):
        repo.initialize()
        app.state.repository = repo
        yield

    app = FastAPI(title='StockTrack Inventory', lifespan=lifespan)
    static_dir = Path(__file__).parent / 'static'

    def get_repository(request: Request) -> ProductRepository:
        return request.app.state.repository

    @app.get('/', response_class=HTMLResponse)
    def home():
        return FileResponse(static_dir / 'index.html')

    @app.get('/health')
    def health(repository: ProductRepository = Depends(get_repository)):
        repository.list()
        return {'status': 'ok', 'database': 'connected'}

    @app.get('/api/products')
    def products(repository: ProductRepository = Depends(get_repository)):
        return repository.list()

    @app.get('/api/products/{product_id}')
    def product(product_id: int, repository: ProductRepository = Depends(get_repository)):
        result = repository.get(product_id)
        if result is None:
            raise HTTPException(404, 'Product not found')
        return result

    @app.post('/api/products', status_code=201)
    def add(data: ProductInput, repository: ProductRepository = Depends(get_repository)):
        return repository.add(data.model_dump())

    @app.put('/api/products/{product_id}')
    def update(product_id: int, data: ProductInput, repository: ProductRepository = Depends(get_repository)):
        result = repository.update(product_id, data.model_dump())
        if result is None:
            raise HTTPException(404, 'Product not found')
        return result

    @app.delete('/api/products/{product_id}', status_code=204)
    def delete(product_id: int, repository: ProductRepository = Depends(get_repository)):
        if not repository.delete(product_id):
            raise HTTPException(404, 'Product not found')

    return app


app = create_app()
