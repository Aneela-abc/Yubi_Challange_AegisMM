"""Streaming toxicity signals; heuristic scores are diagnostics, not proof of informed trading."""
from collections import deque
from statistics import mean

class FlowIntelligence:
    def __init__(self, window=30):
        self.window=window; self.signed_flow=deque(maxlen=window); self.price_moves=deque(maxlen=window)
    def observe(self, signed_qty, mid_return):
        self.signed_flow.append(float(signed_qty)); self.price_moves.append(float(mid_return))
    def score(self):
        if len(self.signed_flow)<3: return 0.0
        flow=sum(self.signed_flow)/(sum(abs(x) for x in self.signed_flow)+1e-9)
        # Directional flow followed by same-direction price movement is a toxicity warning.
        aligned=[(1 if f>=0 else -1)*(1 if r>=0 else -1) for f,r in zip(self.signed_flow,self.price_moves)]
        persistence=sum(aligned)/len(aligned)
        return max(0.0,min(1.0,0.55*abs(flow)+0.45*max(0.0,persistence)))
    def diagnostics(self):
        return {"toxicity_score":self.score(),"flow_imbalance":sum(self.signed_flow)/(sum(abs(x) for x in self.signed_flow)+1e-9) if self.signed_flow else 0.0,
                "observations":len(self.signed_flow)}
