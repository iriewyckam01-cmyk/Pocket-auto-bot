import time
import streamlit as st
from streamlit_autorefresh import st_autorefresh
from engine.market import next_price, make_candles
from engine.strategy import analyse
from engine.risk import can_open_trade
from engine.simulator import settle_expired, open_demo_trade

st.set_page_config(page_title="Pocket Auto Bot", page_icon="📈", layout="wide")
st.title("📈 Pocket Auto Bot")
st.caption("Prototype de démonstration — aucune connexion ni aucun ordre réel Pocket Option.")

if "prices" not in st.session_state:
    st.session_state.prices = [1.0820]
    st.session_state.balance = 1000.0
    st.session_state.trades = []
    st.session_state.pending = []
    st.session_state.running = False
    st.session_state.last_signal = None
    st.session_state.last_tick = time.time()

with st.sidebar:
    st.header("Paramètres")
    asset = st.selectbox("Actif de démonstration", ["NZD/JPY OTC (simulé)", "EUR/USD (simulé)"])
    expiry = st.selectbox("Expiration", [15, 30, 60], index=0)
    stake = st.number_input("Mise fixe ($)", min_value=1.0, max_value=100.0, value=5.0, step=1.0)
    payout = st.slider("Rendement net simulé (%)", 50, 95, 85)
    min_score = st.slider("Score minimum", 50, 100, 80)
    max_trades = st.number_input("Nombre maximum de transactions", 1, 100, 10)
    st.warning("Mode démo uniquement. Ne saisis jamais ton mot de passe ou tes cookies Pocket Option ici.")
    start = st.toggle("Démarrer l'automatisation démo", value=st.session_state.running)
    st.session_state.running = start
    if st.button("Arrêt d'urgence", type="primary", use_container_width=True):
        st.session_state.running = False
        st.session_state.pending = []
        st.rerun()
    if st.button("Réinitialiser la simulation", use_container_width=True):
        for k in ["prices", "trades", "pending"]:
            st.session_state.pop(k, None)
        st.session_state.balance = 1000.0
        st.session_state.running = False
        st.rerun()

# One simulated market update per refresh; no external quote feed is used.
if st.session_state.running:
    st_autorefresh(interval=1000, key="market_refresh")
    st.session_state.prices.append(next_price(st.session_state.prices[-1]))
    st.session_state.prices = st.session_state.prices[-500:]
    settle_expired(st.session_state.pending, st.session_state.trades,
                   st.session_state.prices[-1], st.session_state.balance, payout)
    # settle_expired updates mutable collections; balance is recomputed from closed P/L.
    closed_pl = sum(t["profit"] for t in st.session_state.trades)
    st.session_state.balance = 1000.0 + closed_pl

candles = make_candles(st.session_state.prices)
signal = analyse(candles)
st.session_state.last_signal = signal

c1, c2, c3, c4 = st.columns(4)
c1.metric("Solde démo", f"${st.session_state.balance:,.2f}")
c2.metric("Cours simulé", f"{st.session_state.prices[-1]:.5f}")
c3.metric("Signal", signal["direction"])
c4.metric("Score indicatif", f'{signal["score"]}/100')

st.subheader("Analyse du marché")
st.write(signal["explanation"])
st.line_chart(st.session_state.prices, height=250)

if st.session_state.running and signal["direction"] in ("CALL", "PUT"):
    if signal["score"] >= min_score and can_open_trade(
        st.session_state.balance, stake, len(st.session_state.trades) + len(st.session_state.pending),
        int(max_trades), st.session_state.pending
    ):
        # Avoid opening repeatedly on the same signal tick.
        last = st.session_state.pending[-1]["opened_at"] if st.session_state.pending else 0
        if time.time() - last >= expiry:
            open_demo_trade(st.session_state.pending, signal["direction"], stake, expiry,
                            st.session_state.prices[-1])

st.subheader("Transactions en attente")
if st.session_state.pending:
    st.dataframe(st.session_state.pending, use_container_width=True)
else:
    st.info("Aucune transaction en attente.")

st.subheader("Historique démo")
if st.session_state.trades:
    st.dataframe(list(reversed(st.session_state.trades[-50:])), use_container_width=True)
else:
    st.info("Aucune transaction terminée.")

st.caption("Le score est un indicateur heuristique interne, pas une probabilité de gain. Les prix et résultats sont entièrement simulés.")
