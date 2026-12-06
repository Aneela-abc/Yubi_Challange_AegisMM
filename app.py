from __future__ import annotations
import sys
from pathlib import Path
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'src'))
from simulator import run_simulation
from market_maker import AegisMarketMaker, AgentConfig, MarketState

st.set_page_config(page_title='AegisMM | Market Intelligence',page_icon='🛡️',layout='wide')
st.markdown('''<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}.stApp{background:radial-gradient(circle at 85% 0%,#172b49 0,#0a1220 38%,#080e18 80%);color:#edf4ff}.block-container{padding-top:2rem;max-width:1500px}h1,h2,h3{font-family:'Space Grotesk',sans-serif;color:#f4f8ff}[data-testid="stMetric"]{background:linear-gradient(135deg,rgba(24,43,68,.95),rgba(13,25,42,.95));border:1px solid rgba(115,161,210,.22);padding:17px 19px;border-radius:15px}[data-testid="stMetricLabel"]{color:#9fb5d0}[data-testid="stMetricValue"]{color:#f2f7ff}section[data-testid="stSidebar"]{background:#0d1929}.stButton>button{background:linear-gradient(90deg,#2dd4bf,#60a5fa);color:#061421;border:0;border-radius:10px;font-weight:700}.panel{background:rgba(16,31,51,.82);border:1px solid rgba(116,160,207,.2);padding:18px 20px;border-radius:16px;margin-bottom:12px}.muted{color:#9db1c9}.pill{display:inline-block;padding:5px 10px;border-radius:99px;background:rgba(45,212,191,.13);color:#5eead4;font-size:12px;font-weight:700}
</style>''',unsafe_allow_html=True)
st.markdown('<span class="pill">YUBI ENGINEERING CAMPUS CHALLENGE · PROBLEM 03</span>',unsafe_allow_html=True)
st.title('🛡️ AegisMM')
st.markdown('### Adaptive adversarial market-making intelligence')
st.markdown('<p class="muted">A simulation and risk-observability workbench for inventory-aware quoting, volatility adaptation and toxic order-flow protection.</p>',unsafe_allow_html=True)
with st.sidebar:
 st.header('Simulation controls');steps=st.slider('Market events',500,15000,5000,500);seed=st.number_input('Random seed',1,999999,17);st.caption('A fixed seed makes each run reproducible.');run=st.button('▶ Run market simulation',use_container_width=True);st.divider();st.header('Evaluation scope');st.caption('Baseline market · Adversarial flow · Inventory constraints · P&L and drawdown');st.info('Synthetic simulation only. No live orders or real capital are used.')
if 'results' not in st.session_state or run:
 with st.spinner('Simulating market regimes and evaluating the agent...'):
  st.session_state.results=(run_simulation(int(steps),int(seed),False),run_simulation(int(steps),int(seed),True),int(steps),int(seed))
baseline,adversarial,used_steps,used_seed=st.session_state.results
st.markdown('<div class="panel"><b>ENGINE STATUS</b>　<span class="pill">SIMULATION COMPLETE</span><br><span class="muted">Deterministic replay · two market regimes · seeded event stream</span></div>',unsafe_allow_html=True)
c1,c2,c3,c4=st.columns(4);c1.metric('Adversarial P&L',f'{adversarial.final_pnl:,.2f}');c2.metric('Adversarial Sharpe-like',f'{adversarial.sharpe:.3f}');c3.metric('Maximum drawdown',f'{adversarial.max_drawdown:,.2f}');c4.metric('Executed fills',f'{adversarial.fills:,}')
left,right=st.columns([1.55,1])
with left:
 st.subheader('Equity trajectory');fig=go.Figure();fig.add_trace(go.Scatter(y=baseline.equity_curve,mode='lines',name='Baseline',line=dict(color='#60a5fa',width=2)));fig.add_trace(go.Scatter(y=adversarial.equity_curve,mode='lines',name='Adversarial',line=dict(color='#2dd4bf',width=2)));fig.update_layout(template='plotly_dark',paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(9,18,31,.65)',height=390,margin=dict(l=10,r=10,t=25,b=10),xaxis_title='Market event',yaxis_title='Marked-to-market P&L',legend=dict(orientation='h',y=1.12),hovermode='x unified');st.plotly_chart(fig,use_container_width=True)
with right:
 st.subheader('Regime comparison');df=pd.DataFrame({'Metric':['P&L','Sharpe-like','Max drawdown','Fills','Fill rate (%)'],'Baseline':[baseline.final_pnl,baseline.sharpe,baseline.max_drawdown,baseline.fills,baseline.fill_rate*100],'Adversarial':[adversarial.final_pnl,adversarial.sharpe,adversarial.max_drawdown,adversarial.fills,adversarial.fill_rate*100]});st.dataframe(df,hide_index=True,use_container_width=True);st.caption('Sharpe-like is per simulation step and is not annualized.')
st.divider();st.subheader('Risk & execution observability');a,b,c=st.columns(3);a.metric('Final inventory',f'{adversarial.final_inventory:+d} units');b.metric('Fill rate',f'{adversarial.fill_rate*100:.2f}%');c.metric('Events simulated',f'{used_steps:,}')
st.markdown('''<div class="panel"><b>Protection mechanisms</b><br><br>🧭 <b>Inventory skew</b> — reservation price shifts to encourage inventory reduction.<br>🌊 <b>Toxic-flow filter</b> — pauses quoting when the blended toxicity score crosses its threshold.<br>📉 <b>Volatility-aware spread</b> — widens quotes as EWMA volatility rises.<br>⛔ <b>Hard position ceiling</b> — disables risk-increasing quotes at the inventory boundary.<br>🔒 <b>Quote integrity</b> — tick alignment and non-crossing quote constraints.</div>''',unsafe_allow_html=True)
st.subheader('Indicative quote laboratory');st.caption('Evaluate one illustrative market snapshot. This is a diagnostic, not an exchange connection.')
x,y,z=st.columns(3);mid=x.number_input('Mid price',min_value=1.0,value=100.0,step=.5);width=y.number_input('Market spread',min_value=.01,value=.04,step=.01);flow=z.slider('Aggressive trade imbalance',-1.0,1.0,.25,.05)
u,v=st.columns(2);inventory=u.slider('Current inventory',-20,20,4);depth=v.slider('Displayed depth per side',1,100,20)
if st.button('Calculate indicative quote'):
 agent=AegisMarketMaker(AgentConfig());agent.inventory=inventory;quote=agent.make_quote(MarketState(1,mid-width/2,mid+width/2,depth,depth,flow));p,q,r=st.columns(3);p.metric('Bid quote','PAUSED' if quote.bid is None else f'{quote.bid:.2f}');q.metric('Ask quote','PAUSED' if quote.ask is None else f'{quote.ask:.2f}');r.metric('Toxicity score',f'{quote.toxicity:.3f}');st.caption(f'Decision: {quote.reason} · Reservation: {quote.reservation_price:.4f} · Half-spread: {quote.half_spread:.4f}')
st.divider();st.subheader('Engineering notes');n1,n2,n3=st.columns(3);n1.markdown('**Deterministic core**\n\nSame seed and parameters reproduce the same event path.');n2.markdown('**Invariant-driven**\n\nPosition limits and quote validation are enforced in the strategy layer.');n3.markdown('**Honest scope**\n\nNot yet connected to Yubi private tournament protocol.');st.caption(f'Replay: {used_steps:,} events · seed {used_seed} · AegisMM research prototype')

st.divider()
st.header("AegisMM 2.0 · Engineering laboratory")
st.caption("Additional order-book, flow-intelligence, risk and benchmark modules included in this build.")
import sys, time
sys.path.insert(0, str(ROOT / "src"))
from benchmark import benchmark
from flow_intelligence import FlowIntelligence
from risk_engine import RiskEngine, RiskLimits
from order_book import Order, OrderBook
from competitors import AdversarialMarket

tab1,tab2,tab3,tab4 = st.tabs(["Order book","Toxic-flow lab","Risk controls","Performance benchmark"])
with tab1:
    ob=OrderBook()
    ob.submit_limit(Order("ask-1","maker-A","sell",100.05,8,1))
    ob.submit_limit(Order("ask-2","maker-B","sell",100.05,5,2))
    ob.submit_limit(Order("bid-1","maker-C","buy",99.95,10,1))
    qty=st.slider("Incoming marketable buy quantity",1,20,10,key="lobqty")
    rem=ob.submit_limit(Order("taker-demo","demo-user","buy",100.05,qty,3))
    st.metric("Unfilled quantity",rem)
    st.dataframe([{"Maker":f.maker,"Execution price":f.price,"Filled quantity":f.quantity} for f in ob.fills],use_container_width=True)
    st.json(ob.snapshot())
with tab2:
    flow=FlowIntelligence()
    for i in range(30): flow.observe(2 if i%5 else -1, .0008 if i%5 else -.0002)
    diag=flow.diagnostics()
    st.metric("Illustrative toxicity warning",f"{diag['toxicity_score']:.3f}")
    st.metric("Signed flow imbalance",f"{diag['flow_imbalance']:.3f}")
    st.caption("Heuristic warning score only; it is not a claim that a trader is informed.")
with tab3:
    inv=st.number_input("Current inventory for pre-trade check",value=10,step=1)
    order_qty=st.number_input("Proposed order quantity",value=3,min_value=1,step=1)
    side=st.selectbox("Proposed side",["buy","sell"])
    risk=RiskEngine(RiskLimits())
    ok,reason=risk.approve(side,int(order_qty),100.0,int(inv),0.0)
    st.metric("Pre-trade decision","APPROVED" if ok else "REJECTED")
    st.write("Reason:",reason)
    st.caption("Includes order-size, inventory, notional, daily-loss and kill-switch checks.")
with tab4:
    iterations=st.select_slider("Benchmark iterations",[1000,5000,10000,25000],value=5000)
    if st.button("Run local strategy benchmark"):
        with st.spinner("Measuring strategy decision latency..."):
            bench=benchmark(int(iterations))
        b1,b2,b3=st.columns(3)
        b1.metric("Events / second",f"{bench['events_per_second']:,.0f}")
        b2.metric("P50 latency",f"{bench['latency_us_p50']:.2f} μs")
        b3.metric("P99 latency",f"{bench['latency_us_p99']:.2f} μs")
        st.json(bench)
    st.caption("Results depend on your machine and Python environment; rerun on the evaluation host.")
st.info("Tournament adapter is deliberately unconfigured until Yubi supplies its official message schema, order lifecycle and execution contract.")
