import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from order_book import Order, OrderBook
from risk_engine import RiskEngine, RiskLimits
from flow_intelligence import FlowIntelligence
from tournament_adapter import parse_observation, ProtocolNotConfigured

class EngineV2Tests(unittest.TestCase):
    def test_price_time_and_partial_fill(self):
        b=OrderBook()
        b.submit_limit(Order("a","maker1","sell",101,5,1))
        b.submit_limit(Order("b","maker2","sell",101,2,2))
        taker=Order("t","taker","buy",101,4,3)
        b.submit_limit(taker)
        self.assertEqual([f.quantity for f in b.fills],[4])
        self.assertEqual(b.asks[0].remaining,1)
        self.assertEqual(b.fills[0].maker,"maker1")
    def test_market_order_partial_fill(self):
        b=OrderBook(); b.submit_limit(Order("s","maker","sell",101,2,1))
        rem=b.submit_market(Order("m","taker","buy",None,5,2))
        self.assertEqual(rem,3)
    def test_cancel_owner_and_unknown(self):
        b=OrderBook(); b.submit_limit(Order("x","alice","buy",99,1,1))
        with self.assertRaises(PermissionError): b.cancel("x","bob")
        self.assertTrue(b.cancel("x","alice")); self.assertFalse(b.cancel("x","alice"))
    def test_risk_inventory_and_kill_switch(self):
        r=RiskEngine(RiskLimits(max_inventory=2,max_order_qty=3,max_notional=1000,max_daily_loss=10))
        self.assertFalse(r.approve("buy",3,10,0,0)[0])
        r.record_pnl(-10); self.assertFalse(r.approve("sell",1,10,0,0)[0])
    def test_toxicity_bounded(self):
        f=FlowIntelligence()
        for _ in range(10): f.observe(3,.01)
        self.assertGreaterEqual(f.score(),0); self.assertLessEqual(f.score(),1)
    def test_protocol_fails_closed(self):
        with self.assertRaises(ProtocolNotConfigured): parse_observation({})
if __name__=="__main__": unittest.main()
