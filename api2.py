import pandas as pd
import sqlite3
from fastapi import FastAPI
from typing import List
from pydantic import BaseModel
import uuid

conexao = sqlite3.connect('etfs.db')
etfs_db = pd.read_sql('SELECT * FROM etfs', conexao)
conexao.close()

app = FastAPI(title='APP de ETFs')

class ETF(BaseModel):
    id: int
    uuid: uuid.UUID
    symbol: str
    name: str
    country: str

# GET - listar todos os ETFs
@app.get(path='/etfs', response_model=List[ETF])
async def listar_etfs():
    dados_em_dicionario = etfs_db.head(100).to_dict(orient="records")
    return [ETF(**dados) for dados in dados_em_dicionario]