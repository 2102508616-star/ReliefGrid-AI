import streamlit as st
import pandas as pd
from datetime import datetime
from agents import ReliefOrchestrator, demo_data
from utils import make_map, make_dispatch_csv

st.set_page_config(page_title="ReliefGrid AI | Emergency Operations", page_icon="🚨", layout="wide")
st.markdown("""
<style>
:root { color-scheme: dark; }
.stApp {background:#09111f;color:#edf3ff}
.block-container{padding-top:1.2rem;max-width:1550px}
[data-testid="stMetric"]{background:#121f32;border:1px solid #2a3c57;padding:14px;border-radius:12px}
.hero{background:linear-gradient(110deg,#142c48,#27203e);border:1px solid #354a68;padding:22px 24px;border-radius:16px}
.muted{color:#a9bad2;font-size:13px}
.agent{background:#111f32;border:1px solid #2a3c57;padding:13px;border-radius:12px;min-height:135px}
.tag{display:inline-block;background:#164b3d;color:#b9f4d9;padding:4px 9px;border-radius:20px;font-size:12px}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><div class="muted">AUTONOMOUS EMERGENCY RESPONSE • MULTI-AGENT LOGISTICS</div><h1 style="margin:6px 0 2px">🚨 ReliefGrid AI</h1><div class="muted">One command centre. Five specialised agents. Coordinated relief.</div></div>', unsafe_allow_html=True)

with st.sidebar:
    st.header("Mission controls")
    st.caption("PROTOTYPE · Simulation mode")
    scenario = st.selectbox("Emergency scenario", ["Assam flood response", "Cyclone supply disruption", "Landslide relief operation", "Urban supply disruption"])
    severity = st.slider("Disaster severity", 1, 10, 7)
    affected = st.number_input("People requiring assistance", 500, 100000, 12000, step=500)
    fuel = st.select_slider("Fleet fuel availability", ["Critical", "Limited", "Normal"], value="Limited")
    blocked = st.multiselect("Simulated blocked corridors", ["North bridge", "River road", "Hill bypass"], default=["River road"])
    st.divider()
    st.caption("Change any input, then run the mission to trigger agent reassessment.")
    run = st.button("⚡ Run coordinated response", type="primary", use_container_width=True)
    st.caption("No live emergency dispatch or verified vehicle tracking is performed.")

if "result" not in st.session_state:
    st.session_state.result = ReliefOrchestrator().run(scenario, severity, int(affected), fuel, blocked)
if run:
    st.session_state.result = ReliefOrchestrator().run(scenario, severity, int(affected), fuel, blocked)
    st.session_state.approved = False
result = st.session_state.result

st.markdown("### Situation overview")
a,b,c,d = st.columns(4)
a.metric("People requiring aid", f"{affected:,}")
b.metric("Priority relief zones", len(result["zones"]))
c.metric("Vehicles allocated", result["vehicles_assigned"])
d.metric("Plan readiness", f'{result["readiness"]}%')

tab1,tab2,tab3,tab4 = st.tabs(["🗺️ Operations map", "📦 Supplies & dispatch", "🤖 Agent collaboration", "📈 Mission insights"])
with tab1:
    l,r = st.columns([1.25,1])
    with l:
        st.subheader("Relief zones")
        st.components.v1.html(make_map(result["zones"], result["dispatch"]), height=480, scrolling=False)
        st.caption("Illustrative map and synthetic coordinates. Confirm routes with official authorities before real use.")
    with r:
        st.subheader("Affected-zone priorities")
        st.dataframe(pd.DataFrame(result["zones"])[["zone","people","priority_score","risk_label","recommended_route"]], use_container_width=True, hide_index=True)
        st.info("Priority score combines estimated need, severity and route accessibility. It is a prototype heuristic, not an official emergency classification.")
with tab2:
    st.subheader("Regional supply inventory")
    st.dataframe(pd.DataFrame(result["inventory"]), use_container_width=True, hide_index=True)
    st.subheader("Recommended vehicle assignments")
    dispatch_df = pd.DataFrame(result["dispatch"])
    if not dispatch_df.empty:
        st.dataframe(dispatch_df, use_container_width=True, hide_index=True)
        st.download_button("⬇️ Download dispatch plan (CSV)", make_dispatch_csv(dispatch_df), "reliefgrid_dispatch_plan.csv", "text/csv")
    else:
        st.warning("No assignments could be made with the current constraints.")
with tab3:
    st.subheader("Five-agent collaboration network")
    cols = st.columns(5)
    for col, agent in zip(cols, result["agents"]):
        with col:
            st.markdown(f'<div class="agent"><div style="font-size:25px">{agent["icon"]}</div><b>{agent["name"]}</b><p class="muted">{agent["status"]}</p><span class="tag">{agent["output"]}</span></div>', unsafe_allow_html=True)
    st.subheader("Decision and handoff log")
    for event in result["timeline"]:
        with st.expander(f'{event["agent"]} · {event["event"]}', expanded=False):
            st.write(event["detail"])
            st.caption(f'Input: {event["input"]}  →  Output: {event["output"]}')
with tab4:
    st.subheader("Resource coverage")
    cover = pd.DataFrame(result["coverage"])
    st.bar_chart(cover.set_index("resource")[["available","requested"]])
    st.subheader("Mission constraints")
    for note in result["constraints"]:
        st.write("• " + note)

st.markdown("---")
st.subheader("Human-in-the-loop dispatch approval")
st.warning("This prototype only records approval in this browser session. It does not contact suppliers, drivers or emergency services.")
x,y = st.columns([1,3])
with x:
    if st.button("Approve demo dispatch", type="primary", disabled=not bool(result["dispatch"])):
        st.session_state.approved = True
    if st.button("Clear approval"):
        st.session_state.approved = False
with y:
    if st.session_state.get("approved", False):
        st.success("Demo dispatch plan approved by the coordinator. No real-world dispatch was sent.")
    else:
        st.info("Awaiting coordinator approval.")
st.caption(f"ReliefGrid AI prototype · {datetime.now().strftime('%d %b %Y %H:%M:%S')} · Simulation data only")
