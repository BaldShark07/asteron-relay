import streamlit as st
import pandas as pd
import time
from datetime import datetime, timedelta
import random

st.set_page_config(
    page_title="ASTRA Enterprise | Asteron",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for a sleek, enterprise SaaS look
st.markdown("""
<style>
    .stApp { background-color: #0E1117; color: #FAFAFA; }
    .stButton > button { border-radius: 6px; font-weight: 600; }
    .stButton > button[kind="primary"] { background-color: #E50914; border-color: #E50914; }
    .stButton > button[kind="primary"]:hover { background-color: #B20710; }
    .wa-bubble-in { background-color: #202c33; color: #e9edef; padding: 12px; border-radius: 0px 12px 12px 12px; margin-bottom: 10px; }
    .wa-bubble-out { background-color: #005c4b; color: #e9edef; padding: 12px; border-radius: 12px 0px 12px 12px; margin-bottom: 10px; margin-left: auto; text-align: right; }
</style>
""", unsafe_allow_html=True)

# --- FAKE ENTERPRISE DATABASE & PRE-SEEDED SCALE ---
if "outlets_total" not in st.session_state:
    st.session_state.outlets_total = 1050
if "primary_dealers" not in st.session_state:
    st.session_state.primary_dealers = 620
if "ev_ready_outlets" not in st.session_state:
    st.session_state.ev_ready_outlets = 420

# Unified CRM Lead Queue (Syncs Digital & Walk-In)
if "crm_leads" not in st.session_state:
    st.session_state.crm_leads = [
        {
            "lead_id": "LD-8091", "name": "Aarav Sharma", "contact": "+91 98765 43210", 
            "city": "Pune (Baner)", "vehicle": "Asteron V-Max",
            "channel": "Digital Enquiry", "status": "Pending Confirmation", 
            "timestamp": datetime.now() - timedelta(minutes=20), "sales_exec": "Unassigned"
        },
        {
            "lead_id": "LD-8092", "name": "Priya Nair", "contact": "+91 91234 56789", 
            "city": "Mumbai (Andheri)", "vehicle": "Project Vega EV",
            "channel": "Showroom Walk-In", "status": "In Progress", 
            "timestamp": datetime.now() - timedelta(minutes=55), "sales_exec": "Rohan K." # Triggers SLA breach
        }
    ]

# Regional Activity Feed
if "activity_feed" not in st.session_state:
    st.session_state.activity_feed = [
        {"time": "10 mins ago", "region": "West Hub (Pune)", "action": "Test Drive Completed", "model": "Asteron V-Max"},
        {"time": "25 mins ago", "region": "North Hub (Delhi)", "action": "Service Drop-off", "model": "Asteron Zephyr"},
        {"time": "42 mins ago", "region": "South Hub (Bangalore)", "action": "Vehicle Purchase Finalized", "model": "Asteron E-Core"}
    ]

# Master Vehicle Catalog (Including Project Vega EV)
VEHICLES = {
    "Asteron Zephyr": {
        "type": "Sedan", "fuel": "Petrol", "price": "₹14.5 Lakh",
        "desc": "Executive city sedan engineered with autonomous urban assist.",
        "specs": ["18.4 kmpl", "5★ Global NCAP", "Level 2 ADAS"]
    },
    "Asteron V-Max": {
        "type": "SUV", "fuel": "Diesel", "price": "₹18.2 Lakh",
        "desc": "Rugged all-terrain family SUV featuring adaptive terrain dynamics.",
        "specs": ["15.2 kmpl", "AWD Terrain Response", "7 Seater"]
    },
    "Project Vega (Upcoming EV)": {
        "type": "EV", "fuel": "Pure Electric", "price": "₹18.5 Lakh (Est.)",
        "desc": "Compact electric SUV launching in 15 months. Groundbreaking aerodynamic profile.",
        "specs": ["600 km Range", "Solid-State Ready", "Level 3 Autonomous"]
    }
}

# --- STATE MANAGEMENT ---
if "current_page" not in st.session_state:
    st.session_state.current_page = "home"
if "customer_profile" not in st.session_state:
    st.session_state.customer_profile = None

# --- SIDEBAR CONTROL CENTER ---
st.sidebar.title("⚡ ASTRA Ecosystem")
system_view = st.sidebar.radio(
    "Select Ecosystem Portal:", 
    ["1. Customer Portal (ASTRA)", "2. Dealer Operations Hub", "3. Corporate HQ Analytics"]
)
st.sidebar.markdown("---")

# ==========================================
# 1. CUSTOMER PORTAL (ASTRA)
# ==========================================
if system_view == "1. Customer Portal (ASTRA)":
    
    with st.sidebar:
        st.markdown("### 👤 User Persona")
        customer_mode = st.radio("Access Mode:", ["New Prospect (Discovery)", "Connected Owner (Post-Purchase)"])

    # ROUTER: HOME PAGE
    if st.session_state.current_page == "home":
        if customer_mode == "New Prospect (Discovery)":
            st.title("Welcome to ASTRA Discovery")
            st.markdown("##### *Your intelligent automotive concierge.*")
            st.markdown("---")
            
            # Progressive Profiling: Step 1
            if st.session_state.customer_profile is None:
                st.subheader("Step 1: Regional Sync")
                st.markdown("Provide basic details to map local road tax and find your nearest experience hub.")
                
                with st.form("onboarding_form"):
                    full_name = st.text_input("Full Name")
                    contact = st.text_input("Contact Number (WhatsApp)")
                    col_c1, col_c2 = st.columns(2)
                    with col_c1:
                        city = st.text_input("City", value="Pune")
                    with col_c2:
                        pincode = st.text_input("Pin Code", value="411045")
                        
                    if st.form_submit_button("Enter Portal", type="primary"):
                        if full_name and contact:
                            st.session_state.customer_profile = {
                                "name": full_name, "contact": contact,
                                "city": city, "pincode": pincode
                            }
                            # Sync to dealer CRM
                            st.session_state.crm_leads.insert(0, {
                                "lead_id": f"LD-{random.randint(9000,9999)}", "name": full_name, "contact": contact,
                                "city": f"{city} ({pincode})", "vehicle": "Exploring",
                                "channel": "Digital Enquiry", "status": "Pending Confirmation",
                                "timestamp": datetime.now(), "sales_exec": "Unassigned"
                            })
                            st.rerun()
                        else:
                            st.error("Please enter Name and Contact.")
            else:
                profile = st.session_state.customer_profile
                st.success(f"Welcome, **{profile['name']}**! Synced to: **{profile['city']}**")
                
                c_left, c_right = st.columns([1, 1], gap="large")
                with c_left:
                    st.subheader("Explore Vehicles")
                    if st.button("🚗 View Catalog & AI Matcher", use_container_width=True):
                        st.session_state.current_page = "explore"
                        st.rerun()
                    if st.button("📍 Book Test Drive (Toyota-Style Routing)", use_container_width=True):
                        st.session_state.current_page = "booking"
                        st.rerun()
                with c_right:
                    with st.container(border=True):
                        st.markdown("### 🌟 Project Vega EV")
                        st.markdown("Launching in 15 months across 420 EV-ready outlets.")
                        if st.button("Explore Project Vega"):
                            st.session_state.current_page = "vega"
                            st.rerun()

        # Connected Owner View (Predictive Maintenance & SOS)
        else:
            st.title("🚗 Connected Owner Dashboard")
            st.markdown("Active Asset: **Asteron V-Max (MH-12-AB-1234)**")
            st.markdown("---")
            
            c1, c2 = st.columns(2)
            with c1:
                with st.container(border=True):
                    st.subheader("🤖 Predictive Maintenance")
                    st.warning("⚠️ **Brake Pads at 78% wear.**\nBased on telemetry, service is required within 14 days.")
                    if st.button("🔧 Book Live Service Slot", type="primary"):
                        st.session_state.current_page = "service"
                        st.rerun()
            with c2:
                with st.container(border=True):
                    st.subheader("🚨 Emergency RSA")
                    st.markdown("Vehicle broken down? Dispatch nearest dealer rescue team.")
                    if st.button("🚨 TRIGGER SOS RESCUE", use_container_width=True):
                        st.error("SOS Triggered! Dispatching tow unit from Asteron Baner Hub (3.2km away).")

    # ROUTER: EXPLORE CATALOG
    elif st.session_state.current_page == "explore":
        if st.button("← Back"): st.session_state.current_page = "home"; st.rerun()
        st.title("Vehicle Catalog")
        for name, car in VEHICLES.items():
            with st.container(border=True):
                st.subheader(name)
                st.markdown(f"**{car['price']}** | {car['desc']}")
                if st.button(f"Book Test Drive for {name}", key=name):
                    st.session_state.current_page = "booking"
                    st.rerun()

    # ROUTER: PROJECT VEGA
    elif st.session_state.current_page == "vega":
        if st.button("← Back"): st.session_state.current_page = "home"; st.rerun()
        st.title("⚡ Project Vega (Pre-Launch)")
        st.info("Solid-State Battery | 600km Range | Level 3 Autonomous")
        if st.button("Secure Priority Pre-Booking", type="primary"):
            st.success("Priority reservation secured!")

    # ROUTER: TOYOTA-STYLE BOOKING
    elif st.session_state.current_page == "booking":
        if st.button("← Back"): st.session_state.current_page = "home"; st.rerun()
        st.title("📍 Test Drive Routing")
        
        mode = st.radio("Select Routing Method:", ["Path A: Manual Selection", "Path B: Auto-Locate via Pin Code"])
        if mode == "Path A: Manual Selection":
            st.selectbox("State", ["Maharashtra", "Delhi", "Karnataka"])
            st.selectbox("City", ["Pune", "Mumbai"])
            st.selectbox("Dealership", ["Asteron Flagship - Baner", "Asteron Express - Kothrud"])
            if st.button("Confirm Manual Booking", type="primary"):
                st.success("Test Drive confirmed!")
        else:
            pin = st.session_state.customer_profile['pincode'] if st.session_state.customer_profile else "411045"
            st.info(f"AI Routing active for Pin: {pin}")
            st.markdown("Nearest hub: **Asteron Flagship - Baner (3.2 km away)**")
            if st.button("Confirm Auto-Assigned Booking", type="primary"):
                st.success("Booking confirmed at nearest hub!")

    # ROUTER: LIVE SERVICE SLOTS
    elif st.session_state.current_page == "service":
        if st.button("← Back"): st.session_state.current_page = "home"; st.rerun()
        st.title("🔧 Live Service Slot Booking")
        st.selectbox("Available Service Bays", ["Baner Hub - Bay 02 (Tomorrow 10am)", "Kothrud Hub - Bay 04 (Thursday 2pm)"])
        if st.button("Lock Service Slot", type="primary"):
            st.success("Slot locked. Parts reserved in dealer inventory.")

# ==========================================
# 2. DEALER OPERATIONS HUB
# ==========================================
elif system_view == "2. Dealer Operations Hub":
    st.title("🏢 Local Dealer Command Center")
    st.markdown("##### *Unified CRM & SLA Escalation Dashboard*")
    
    # Manual Walk-In Creation
    with st.expander("➕ Create Manual Showroom Walk-In Profile"):
        st.markdown("Syncs identical schema as digital leads.")
        with st.form("walkin"):
            w_name = st.text_input("Name")
            w_contact = st.text_input("Contact")
            w_car = st.selectbox("Vehicle", list(VEHICLES.keys()))
            if st.form_submit_button("Push to CRM"):
                st.session_state.crm_leads.insert(0, {
                    "lead_id": f"LD-{random.randint(9000,9999)}", "name": w_name, "contact": w_contact,
                    "city": "Walk-In", "vehicle": w_car, "channel": "Showroom Walk-In", 
                    "status": "Pending", "timestamp": datetime.now(), "sales_exec": "Assigned Locally"
                })
                st.success("Walk-in synced to CRM!")
                st.rerun()
                
    st.markdown("### ⏱️ Active CRM Queue & 45-Min SLA Tracker")
    lead_data = []
    for lead in st.session_state.crm_leads:
        mins = int((datetime.now() - lead["timestamp"]).total_seconds() / 60)
        lead_data.append({
            "Lead ID": lead["lead_id"],
            "Customer": lead["name"],
            "Channel": lead["channel"],
            "Elapsed Time": f"{mins} mins",
            "SLA Status": "🚨 BREACH (>45m)" if mins > 45 else "✅ Safe",
            "Assigned": lead["sales_exec"]
        })
    st.dataframe(pd.DataFrame(lead_data), use_container_width=True)

# ==========================================
# 3. CORPORATE HQ ANALYTICS
# ==========================================
elif system_view == "3. Corporate HQ Analytics":
    st.title("📈 Corporate Executive Suite")
    st.markdown(f"##### *Macro visibility across {st.session_state.outlets_total} outlets.*")
    
    m1, m2, m3 = st.columns(3)
    m1.metric("Network Scale", f"{st.session_state.outlets_total} Outlets", f"{st.session_state.primary_dealers} Dealers")
    m2.metric("Project Vega EV Readiness", f"{st.session_state.ev_ready_outlets} Ready", "40% Compliance")
    m3.metric("Critical SLA Breaches", "1 Flagged", "Requires Action", delta_color="inverse")
    
    st.markdown("---")
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("🚨 SLA Escalation Monitor")
        st.error("⚠️ **Breach Detected:** Lead LD-8092 untouched for >45 mins at Mumbai Andheri hub. Escalate or Re-route immediately.")
    with c2:
        st.subheader("🌐 Regional Live Activity Feed")
        for act in st.session_state.activity_feed:
            st.markdown(f"**{act['time']}** | `{act['region']}` | {act['action']} ({act['model']})")
