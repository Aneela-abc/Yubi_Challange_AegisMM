"""Price-time-priority limit order book with market orders, partial fills and cancels."""
from dataclasses import dataclass, field
from collections import defaultdict
from typing import Optional

@dataclass
class Order:
    order_id: str
    owner: str
    side: str
    price: Optional[float]
    quantity: int
    timestamp: int
    remaining: int = field(init=False)
    def __post_init__(self):
        self.remaining = self.quantity
        if self.side not in ("buy","sell") or self.quantity <= 0:
            raise ValueError("side must be buy/sell and quantity positive")
        if self.side == "limit" or (self.price is not None and self.price <= 0):
            raise ValueError("invalid order price")

@dataclass(frozen=True)
class Fill:
    maker_order_id: str
    taker_order_id: str
    maker: str
    taker: str
    price: float
    quantity: int
    timestamp: int

class OrderBook:
    """Single-symbol LOB. Better price then earlier timestamp then ID wins."""
    def __init__(self):
        self.bids=[]; self.asks=[]; self.orders={}; self.fills=[]
    def submit_limit(self, order: Order):
        if order.price is None: raise ValueError("limit order requires price")
        if order.order_id in self.orders: raise ValueError("duplicate order id")
        self.orders[order.order_id]=order
        self._match(order)
        if order.remaining:
            (self.bids if order.side=="buy" else self.asks).append(order)
            self._sort()
        return order.remaining
    def submit_market(self, order: Order):
        if order.price is not None: raise ValueError("market order price must be None")
        if order.order_id in self.orders: raise ValueError("duplicate order id")
        self.orders[order.order_id]=order
        self._match(order, market=True)
        return order.remaining
    def _sort(self):
        self.bids.sort(key=lambda o:(-o.price,o.timestamp,o.order_id))
        self.asks.sort(key=lambda o:(o.price,o.timestamp,o.order_id))
    def _match(self, incoming, market=False):
        opposite=self.asks if incoming.side=="buy" else self.bids
        while incoming.remaining and opposite:
            resting=opposite[0]
            crosses = market or (incoming.price >= resting.price if incoming.side=="buy" else incoming.price <= resting.price)
            if not crosses: break
            qty=min(incoming.remaining,resting.remaining)
            incoming.remaining-=qty; resting.remaining-=qty
            self.fills.append(Fill(resting.order_id,incoming.order_id,resting.owner,incoming.owner,resting.price,qty,incoming.timestamp))
            if resting.remaining==0:
                opposite.pop(0); self.orders.pop(resting.order_id,None)
    def cancel(self, order_id, owner):
        order=self.orders.get(order_id)
        if order is None: return False
        if order.owner != owner: raise PermissionError("cannot cancel another owner's order")
        book=self.bids if order.side=="buy" else self.asks
        book.remove(order); self.orders.pop(order_id); return True
    def best_bid(self): return self.bids[0].price if self.bids else None
    def best_ask(self): return self.asks[0].price if self.asks else None
    def snapshot(self):
        return {"best_bid":self.best_bid(),"best_ask":self.best_ask(),
                "bid_depth":sum(o.remaining for o in self.bids),
                "ask_depth":sum(o.remaining for o in self.asks)}
