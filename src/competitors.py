"""Simple competing flow generators for adversarial stress experiments."""
import random

class RandomTrader:
    def __init__(self, seed=1): self.rng=random.Random(seed)
    def action(self, mid): return {"side":self.rng.choice(["buy","sell"]),"qty":self.rng.randint(1,3),"informed":False}

class MomentumTrader:
    def action(self, mid, previous_mid):
        return {"side":"buy" if mid>=previous_mid else "sell","qty":2,"informed":False}

class InformedTrader:
    def __init__(self, seed=2): self.rng=random.Random(seed)
    def action(self, mid, latent_value):
        side="buy" if latent_value>mid else "sell"
        return {"side":side,"qty":self.rng.randint(1,4),"informed":True}

class AdversarialMarket:
    def __init__(self, seed=7):
        self.random=RandomTrader(seed); self.momentum=MomentumTrader(); self.informed=InformedTrader(seed+1)
    def next_flow(self, mid, previous_mid, latent_value, regime):
        if regime=="informed": return self.informed.action(mid,latent_value)
        if regime=="momentum": return self.momentum.action(mid,previous_mid)
        return self.random.action(mid)
