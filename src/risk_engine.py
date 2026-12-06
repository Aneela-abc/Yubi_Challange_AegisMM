"""Pre-trade capital, inventory, loss and kill-switch controls."""
from dataclasses import dataclass

@dataclass
class RiskLimits:
    max_inventory:int=25
    max_order_qty:int=5
    max_notional:float=5000.0
    max_daily_loss:float=250.0

class RiskEngine:
    def __init__(self, limits=None):
        self.limits=limits or RiskLimits(); self.kill_switch=False; self.realized_pnl=0.0
    def approve(self, side, qty, price, inventory, cash):
        if self.kill_switch: return False,"kill_switch"
        if side not in ("buy","sell") or qty<=0 or price<=0: return False,"invalid_order"
        if qty>self.limits.max_order_qty: return False,"order_size_limit"
        new_inv=inventory+(qty if side=="buy" else -qty)
        if abs(new_inv)>self.limits.max_inventory: return False,"inventory_limit"
        if abs(cash+(qty*price if side=="sell" else -qty*price))>self.limits.max_notional:
            return False,"capital_limit"
        if self.realized_pnl <= -self.limits.max_daily_loss: return False,"daily_loss_limit"
        return True,"approved"
    def record_pnl(self, pnl):
        self.realized_pnl += pnl
        if self.realized_pnl <= -self.limits.max_daily_loss: self.kill_switch=True
