import streamlit as st
import pandas as pd
from medicine_search import MedicineSearch
from alternatives import Alternatives
from pharmacy_finder import PharmacyFinder
from alert_manager import AlertManager
from notification_manager import NotificationManager

# ─── Init all classes ──────────────────────────────────────────────────────────
medicine_search = MedicineSearch()
alternatives = Alternatives()
pharmacy_finder = PharmacyFinder()
alert_manager = AlertManager()
notification_manager = NotificationManager()

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(page_title="MedDeal 💊", page_icon="💊", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');
* { font-family: 'DM Sans', sans-serif; }
html, body, [data-testid="stAppViewContainer"] { background-color: #0a0f1e; color: #e8eaf0; }
[data-testid="stAppViewContainer"] { background: radial-gradient(ellipse at 20% 20%, #0d1f3c 0%, #0a0f1e 60%); }
h1,h2,h3 { font-family: 'Syne', sans-serif !important; }
.hero { text-align:center; padding:3rem 1rem 2rem; }
.hero-title { font-family:'Syne',sans-serif; font-size:3.8rem; font-weight:800; background:linear-gradient(135deg,#00d4ff,#0099cc,#00ffcc); -webkit-background-clip:text; -webkit-text-fill-color:transparent; }
.hero-sub { color:#7a8aaa; font-size:1.1rem; }
.card { background:rgba(255,255,255,0.04); border:1px solid rgba(0,212,255,0.12); border-radius:16px; padding:1.5rem; margin-bottom:1rem; }
.card-title { font-family:'Syne',sans-serif; font-size:0.75rem; font-weight:600; letter-spacing:0.15em; text-transform:uppercase; color:#00d4ff; margin-bottom:0.75rem; }
.med-detail-row { display:flex; justify-content:space-between; padding:0.5rem 0; border-bottom:1px solid rgba(255,255,255,0.05); font-size:0.9rem; }
.med-detail-row:last-child { border-bottom:none; }
.med-label { color:#7a8aaa; }
.med-value { color:#e8eaf0; font-weight:500; }
.price-badge { display:inline-block; background:linear-gradient(135deg,#00d4ff22,#00ffcc22); border:1px solid #00d4ff55; border-radius:8px; padding:0.3rem 0.8rem; font-family:'Syne',sans-serif; font-size:1.1rem; font-weight:700; color:#00ffcc; }
.pharmacy-card { background:rgba(255,255,255,0.03); border:1px solid rgba(255,255,255,0.08); border-radius:12px; padding:1rem 1.2rem; margin-bottom:0.6rem; display:flex; justify-content:space-between; align-items:center; }
.pharmacy-dist { font-size:0.8rem; color:#00d4ff; background:rgba(0,212,255,0.1); border-radius:6px; padding:0.2rem 0.6rem; }
.alt-pill { display:inline-block; background:rgba(0,255,204,0.08); border:1px solid rgba(0,255,204,0.2); border-radius:20px; padding:0.3rem 0.9rem; margin:0.3rem; font-size:0.85rem; color:#00ffcc; }
.alert-saved { background:rgba(0,255,100,0.08); border:1px solid rgba(0,255,100,0.25); border-radius:12px; padding:1rem; color:#00ff88; }
.alert-triggered { background:rgba(255,200,0,0.08); border:1px solid rgba(255,200,0,0.25); border-radius:12px; padding:1rem; color:#ffc800; margin-bottom:0.5rem; }
.alert-not-reached { background:rgba(255,80,80,0.06); border:1px solid rgba(255,80,80,0.15); border-radius:12px; padding:0.8rem 1.2rem; color:#ff6060; font-size:0.85rem; margin-bottom:0.4rem; }
.stButton > button { background:linear-gradient(135deg,#00d4ff,#00a8cc) !important; color:#0a0f1e !important; font-family:'Syne',sans-serif !important; font-weight:700 !important; border:none !important; border-radius:10px !important; }
.section-label { font-family:'Syne',sans-serif; font-size:0.7rem; letter-spacing:0.2em; text-transform:uppercase; color:#4a5a7a; margin-bottom:1rem; }
</style>
""", unsafe_allow_html=True)

# ─── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-title">💊 MedDeal</div>
    <div class="hero-sub">Medicine Price & Availability Tracker</div>
</div>
""", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["🔍 Search Medicine", "🏪 Nearby Pharmacies", "🔔 My Alerts"])

# ══════════════════════════════════════════════════════
# TAB 1 — Search Medicine
# ══════════════════════════════════════════════════════
with tab1:
    col1, col2 = st.columns([3, 1])
    with col1:
        medicine_input = st.text_input("", placeholder="Enter medicine name (e.g. Aspirin, Ibuprofen...)", label_visibility="collapsed")
    with col2:
        search_btn = st.button("Search 🔍", use_container_width=True)

    if search_btn and medicine_input:

        # ── Step 1: Medicine Search ──
        with st.spinner("Searching OpenFDA..."):
            rxcui = medicine_search.search(medicine_input)

        if not rxcui:
            st.error("❌ Medicine not found or details unavailable.")
        else:
            st.success(f"✅ Found! RxCUI: {rxcui}")

        # ── Step 2: Price from DB ──
        db_price = alert_manager.get_price(medicine_input)
        st.markdown(f"""
        <div class="card">
            <div class="card-title">💰 Price Info</div>
            <div class="med-detail-row">
                <span class="med-label">Medicine</span>
                <span class="med-value">{medicine_input.title()}</span>
            </div>
            <div class="med-detail-row">
                <span class="med-label">Price (INR)</span>
                <span class="price-badge">₹{db_price if db_price else 'Not in DB'}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # ── Step 3: Generic Alternatives ──
        if rxcui:
            with st.spinner("Fetching generic alternatives..."):
                # capture printed output via redirect
                import io, sys
                old_stdout = sys.stdout
                sys.stdout = buffer = io.StringIO()
                alternatives.get_alternatives(rxcui)
                sys.stdout = old_stdout
                output = buffer.getvalue()

            if output:
                st.markdown('<div class="card-title" style="margin-top:1rem;">Generic Alternatives</div>', unsafe_allow_html=True)
                lines = [l for l in output.splitlines() if "Generic Name:" in l]
                pills = "".join([f'<span class="alt-pill">{l.replace("Generic Name:", "").strip()}</span>' for l in lines])
                st.markdown(f'<div style="margin-bottom:1rem">{pills}</div>', unsafe_allow_html=True)

        # ── Step 4: Price Alert ──
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="section-label">Set Price Alert</div>', unsafe_allow_html=True)
        a1, a2, a3 = st.columns([2, 1.5, 1])
        with a1:
            alert_email = st.text_input("Your Email", placeholder="you@email.com")
        with a2:
            alert_price = st.number_input("Target Price (₹)", min_value=0.0, step=1.0)
        with a3:
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("Set Alert 🔔", use_container_width=True):
                if alert_email and alert_price > 0:
                    alert_manager.save_alert(medicine_input, alert_price, alert_email)
                    st.markdown('<div class="alert-saved">✅ Alert saved!</div>', unsafe_allow_html=True)
                else:
                    st.warning("Please fill in email and target price.")

# ══════════════════════════════════════════════════════
# TAB 2 — Nearby Pharmacies
# ══════════════════════════════════════════════════════
with tab2:
    st.markdown('<div class="section-label">Pharmacies near your location</div>', unsafe_allow_html=True)

    if st.button("📍 Find Nearby Pharmacies"):
        with st.spinner("Detecting location & searching..."):
            pharmacies = pharmacy_finder.find_pharmacies()

        if pharmacies:
            for p in pharmacies:
                st.markdown(f"""
                <div class="pharmacy-card">
                    <div>
                        <div style="font-weight:500;">🏪 {p['name']}</div>
                        <div style="color:#7a8aaa;font-size:0.8rem;margin-top:0.2rem;">
                            📞 {p.get('phone','N/A')} &nbsp;|&nbsp; 🕐 {p.get('hours','N/A')}
                        </div>
                    </div>
                    <div class="pharmacy-dist">{p['distance_km']} km</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.warning("⚠️ No pharmacies found nearby.")

# ══════════════════════════════════════════════════════
# TAB 3 — My Alerts
# ══════════════════════════════════════════════════════
with tab3:
    st.markdown('<div class="section-label">Your saved price alerts</div>', unsafe_allow_html=True)

    if st.button("🔄 Check Alerts"):
        alerts = alert_manager.get_alerts()

        if not alerts:
            st.info("No alerts set yet. Search a medicine and set one!")
        else:
            for alert in alerts:
                medicine = alert["medicine"]
                target = alert["target_price"]
                email = alert["email"]
                current_price = alert_manager.get_price(medicine)

                if current_price is not None and current_price <= target:
                    st.markdown(f"""
                    <div class="alert-triggered">
                        🔔 <b>{medicine}</b> dropped to ₹{current_price}!
                        Target was ₹{target}. Sending email to {email}...
                    </div>
                    """, unsafe_allow_html=True)
                    notification_manager.send_email(
                        to=email,
                        medicine=medicine,
                        current_price=current_price,
                        target_price=target
                    )
                else:
                    current_display = f"₹{current_price}" if current_price else "Not in DB"
                    st.markdown(f"""
                    <div class="alert-not-reached">
                        💊 <b>{medicine}</b> — Current: {current_display} | Target: ₹{target} | {email}
                    </div>
                    """, unsafe_allow_html=True)

    # Show all alerts as table
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-label">All Saved Alerts</div>', unsafe_allow_html=True)
    alerts = alert_manager.get_alerts()
    if alerts:
        df = pd.DataFrame(alerts)
        df.columns = ["Medicine", "Target Price (₹)", "Email"]
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.markdown('<div style="color:#4a5a7a;">No alerts saved yet.</div>', unsafe_allow_html=True)