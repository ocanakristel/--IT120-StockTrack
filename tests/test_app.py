import tempfile
import unittest
from pathlib import Path
from fastapi.testclient import TestClient
from app.main import create_app
from app.repository import SQLProductRepository


class InventoryTests(unittest.TestCase):
    def test_crud_validation_and_persistence(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = str(Path(tmp) / 'test.db')
            product = {'name':'Rice seeds','category':'Agricultural supplies','quantity':20,'reorder_level':5,'unit_price_cents':15000}
            with TestClient(create_app(SQLProductRepository(sqlite_path=db))) as client:
                self.assertEqual(client.get('/').status_code, 200)
                self.assertEqual(client.get('/health').json()['database'], 'connected')
                self.assertEqual(client.get('/api/products').json(), [])
                self.assertEqual(client.post('/api/products',json={**product,'quantity':-1}).status_code,422)
                response=client.post('/api/products',json=product)
                self.assertEqual(response.status_code,201)
                pid=response.json()['id']
                self.assertEqual(client.get(f'/api/products/{pid}').json()['name'],'Rice seeds')
                self.assertEqual(client.put(f'/api/products/{pid}',json={**product,'quantity':3}).status_code,200)
            with TestClient(create_app(SQLProductRepository(sqlite_path=db))) as client:
                self.assertEqual(client.get('/api/products').json()[0]['quantity'],3)
                self.assertEqual(client.delete(f'/api/products/{pid}').status_code,204)
                self.assertEqual(client.get(f'/api/products/{pid}').status_code,404)
                self.assertEqual(client.get('/api/products').json(),[])

if __name__=='__main__':
    unittest.main()
