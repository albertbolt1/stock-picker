from pydantic import BaseModel
from typing import List


class Stock(BaseModel):
    name: str
    ticker: str
    sector: str
    reason: str


class StockList(BaseModel):
    stocks: List[Stock]