"""Reproducible microbenchmarks for strategy decision latency and event throughput."""
import statistics, time
from market_maker import AegisMarketMaker, MarketState

def benchmark(iterations=10000):
    agent=AegisMarketMaker(); samples=[]
    start=time.perf_counter()
    for i in range(iterations):
        state=MarketState(i,99.98,100.02,20,20,((i%7)-3)/3)
        t0=time.perf_counter_ns(); agent.make_quote(state); samples.append(time.perf_counter_ns()-t0)
    elapsed=time.perf_counter()-start
    ordered=sorted(samples)
    def pct(p): return ordered[min(len(ordered)-1,int((len(ordered)-1)*p))]/1000
    return {"events":iterations,"elapsed_seconds":elapsed,"events_per_second":iterations/elapsed,
            "latency_us_p50":pct(.50),"latency_us_p95":pct(.95),"latency_us_p99":pct(.99)}
