import streamlit as st
import pandas as pd
import time

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Asteron Relay / ASTRA",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- FAKE DATABASE (Asteron Ecosystem) ---
VEHICLES = {
    "Asteron Zephyr": {
        "type": "Sedan", "fuel": "Petrol", "price": 1450000, "price_str": "₹14.5 Lakh",
        "match": "94%", "image": "🚗", "desc": "Premium city sedan with top-tier comfort and unmatched fuel efficiency.",
        "specs": ["18 kmpl", "5★ Safety", "Automatic", "5 Seater"], "category": "Sedan"
    },
    "Asteron V-Max": {
        "type": "SUV", "fuel": "Diesel", "price": 1820000, "price_str": "₹18.2 Lakh",
        "match": "92%", "image": "🚙", "desc": "Rugged, spacious, and perfect for family trips and tough terrain.",
        "specs": ["15 kmpl", "5★ Safety", "Automatic", "7 Seater"], "category": "SUV"
    },
    "Asteron E-Core": {
        "type": "EV", "fuel": "EV", "price": 2100000, "price_str": "₹21.0 Lakh",
        "match": "88%", "image": "⚡", "desc": "The future of driving. Zero emissions, instant torque, and futuristic tech.",
        "specs": ["450 km range", "5★ Safety", "Automatic", "5 Seater"], "category": "EV"
    },
    "Asteron Apex": {
        "type": "SUV", "fuel": "Hybrid", "price": 2550000, "price_str": "₹25.5 Lakh",
        "match": "85%", "image": "⛰️", "desc": "Luxury hybrid SUV for the environmentally conscious executive.",
        "specs": ["22 kmpl", "5★ Safety", "Automatic", "5 Seater"], "category": "SUV"
    }
}

# --- STATE MANAGEMENT ---
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "current_page" not in st.session_state:
    st.session_state.current_page = "home"  # home, explore, details, quote, service
if "selected_car" not in st.session_state:
    st.session_state.selected_car = "Asteron V-Max"
if "budget_filter" not in st.session_state:
    st.session_state.budget_filter = 2000000
if "fuel_filter" not in st.session_state:
    st.session_state.fuel_filter = "Any"
if "body_filter" not in st.session_state:
    st.session_state.body_filter = "Any"

# --- SIDEBAR (Demo Control Center) ---
st.sidebar.title("⚙️ Asteron Relay Controls")
st.sidebar.markdown("Use this multi-tenant simulator switch for your pitch.")

system_view = st.sidebar.radio(
    "Active Ecosystem Portal:", 
    ["Customer Portal (ASTRA)", "Dealer Portal", "Asteron HQ (Executive)"]
)

st.sidebar.markdown("---")

# ==========================================
# 1. CUSTOMER PORTAL (ASTRA)
# ==========================================
if system_view == "Customer Portal (ASTRA)":
    
    # Simulate Login State
    col1, col2 = st.compat_row if hasattr(st, "compat_row") else st.columns([3, 1]) if hasattr(st, "columns") else (None, None)
    
    with st.sidebar:
        st.markdown("### 👤 User Persona Switcher")
        customer_type = st.radio("Simulate Profile:", ["Guest (New Buyer)", "Allen (Existing Owner)"])

    # ----------------------------------------
    # ROUTER: HOME PAGE
    # ----------------------------------------
    if st.session_state.current_page == "home":
        
        if customer_type == "Guest (New Buyer)":
            st.title("👋 Welcome to ASTRA")
            st.markdown("##### *Your AI companion throughout your vehicle discovery and ownership journey*")
            st.markdown("---")
            
            # Layout matching user wireframe
            c_left, c_right = st.columns([1.2, 1])
            
            with c_left:
                st.markdown("#### 🚗 Explore Vehicles")
                st.markdown("Find the perfect vehicle with AI precision.")
                
                user_input = st.chat_input("Tell me what you're looking for... e.g. SUV under ₹18 lakh")
                if user_input:
                    st.session_state.chat_history.append({"role": "user", "content": user_input})
                    st.session_state.current_page = "explore"
                    st.rerun()
                
                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown("**Quick Start**")
                qc1, qc2 = st.columns(2)
                if qc1.button("👨 Family Vehicle", use_container_width=True):
                    st.session_state.body_filter = "SUV"
                    st.session_state.current_page = "explore"
                    st.rerun()
                if qc2.button("🏙️ City Driving", use_container_width=True):
                    st.session_state.body_filter = "Sedan"
                    st.session_state.current_page = "explore"
                    st.rerun()
                
                qc3, qc4 = st.columns(2)
                if qc3.button("🛣️ Highway Trips", use_container_width=True):
                    st.session_state.body_filter = "SUV"
                    st.session_state.current_page = "explore"
                    st.rerun()
                if qc4.button("⚡ Electric Vehicle", use_container_width=True):
                    st.session_state.fuel_filter = "EV"
                    st.session_state.current_page = "explore"
                    st.rerun()

                st.markdown("<br>", unsafe_allow_html=True)
                if st.button("🚀 Launch Full Explore Engine", type="primary", use_container_width=True):
                    st.session_state.current_page = "explore"
                    st.rerun()

            with c_right:
                st.info("💡 **AI Agent Recommendation Engine Active**\n\nType your preferences into the chat or select a quick option to watch ASTRA instantly match you to your ideal Asteron vehicle.")
                st.markdown("#### Quick Navigation")
                if st.button("💰 Calculate EMI & Quotes", use_container_width=True):
                    st.session_state.current_page = "details"
                    st.rerun()
                if st.button("📍 Find Nearest Dealer", use_container_width=True):
                    st.success("Nearest Dealer: Asteron Hub Pune (3.2 km away)")
            
        else:
            # Existing Customer Dashboard (Allen)
            st.success("Welcome back, **Allen**")
            
            c_left, c_right = st.columns(2)
            with c_left:
                st.markdown("""
                <div style="border:1px solid #ddd; padding:15px; border-radius:10px; background-color:#f9f9f9;">
                    <h4>🚗 Your Vehicle</h4>
                    <h3>Asteron V-Max (MH-12-AB-1234)</h3>
                    <p>Status: Excellent • Odometer: 14,230 km</p>
                </div>
                """, unsafe_allow_html=True)
            with c_right:
                st.markdown("""
                <div style="border:1px solid #ddd; padding:15px; border-radius:10px; background-color:#fdf8e2;">
                    <h4>⚠️ Predictive Maintenance AI Alert</h4>
                    <p><b>Component Watch:</b> Front brake pads operating at 78% wear. Recommended service window in 14 days.</p>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown("#### Owner Quick Actions")
            c1, c2, c3, c4 = st.columns(4)
            if c1.button("🔧 Book Service", use_container_width=True):
                st.session_state.current_page = "service"
                st.rerun()
            c2.button("🛞 Warranty & Docs", use_container_width=True)
            c3.button("📄 Service History", use_container_width=True)
            c4.button("🚗 Upgrade Vehicle", use_container_width=True)

    # ----------------------------------------
    # ROUTER: EXPLORE VEHICLES
    # ----------------------------------------
    elif st.session_state.current_page == "explore":
        if st.button("← Back to Home"):
            st.session_state.current_page = "home"
            st.rerun()
            
        st.subheader("🚗 Explore Vehicles & AI Guided Discovery")
        
        col_left, col_right = st.columns([1.2, 1.8])
        
        with col_left:
            st.markdown("#### Interactive Filters")
            budget = st.slider("Budget", 500000, 3000000, st.session_state.budget_filter, step=100000, format="₹%d")
            body_type = st.selectbox("Body Type", ["Any", "SUV", "Sedan", "EV", "Hybrid"])
            fuel_type = st.selectbox("Fuel Type", ["Any", "Petrol", "Diesel", "EV", "Hybrid"])
            
            st.markdown("---")
            st.markdown("#### AI Chat Assistant")
            ai_query = st.text_input("Ask ASTRA anything...", placeholder="e.g. Best car for long highway family trips")
            if ai_query:
                st.info(f"**ASTRA Agent:** Based on '{ai_query}', I've narrowed down your selection to match your lifestyle.")
        
        with col_right:
            st.markdown("#### Best Match for You • 92%")
            
            # Find best match based on filters
            best_match = "Asteron V-Max"
            if fuel_type == "EV" or body_type == "EV":
                best_match = "Asteron E-Core"
            elif body_type == "Sedans":
                best_match = "Asteron Zephyr"
            elif budget > 2400000:
                best_match = "Asteron Apex"
                
            st.session_state.selected_car = best_match
            car = VEHICLES[best_match]
            
            st.markdown(f"""
            <div style="border:1px solid #e0e0e0; padding:20px; border-radius:12px; background:#ffffff; box-shadow: 0 4px 12px rgba(0,0,0,0.05);">
                <div style="font-size:70px; text-align:center;">{car['image']}</div>
                <h2 style="margin:5px 0;">{best_match}</h2>
                <h4 style="color:#0b57d0; margin-top:0;">{car['price_str']}</h4>
                <p>{car['desc']}</p>
                <p><b>Specs:</b> {" | ".join(car['specs'])}</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Discovery stage buttons (No Get Quote or Test Drive here!)
            bc1, bc2, bc3, bc4 = st.columns(4)
            if bc1.button("👁️ View Details", use_container_width=True):
                st.session_state.current_page = "details"
                st.rerun()
            bc2.button("⚖️ Compare", use_container_width=True)
            bc3.button("❤️ Save", use_container_width=True)
            bc4.button("📤 Share", use_container_width=True)
            
            st.markdown("---")
            st.markdown("##### Similar Asteron Models")
            sc1, sc2, sc3 = st.columns(3)
            sc1.caption("Asteron Zephyr")
            sc2.caption("Asteron E-Core")
            sc3.caption("Asteron Apex")

    # ----------------------------------------
    # ROUTER: VEHICLE DETAILS & SALES FUNNEL
    # ----------------------------------------
    elif st.session_state.current_page == "details":
        if st.button("← Back to Explore"):
            st.session_state.current_page = "explore"
            st.rerun()
            
        car_name = st.session_state.selected_car
        car = VEHICLES[car_name]
        
        st.title(f"{car_name} - Detailed Specification")
        st.markdown(f"**{car['desc']}**")
        
        st.markdown(f"<h1 style='text-align:center; font-size:70px;'>{car['image']}</h1>", unsafe_allow_html=True)
        
        tab1, tab2, tab3 = st.tabs(["Specifications & Safety", "EMI Calculator", "AI Review Summary"])
        with tab1:
            st.write(f"**Price:** {car['price_str']}" )
            st.write(f"**Fuel Configuration:** {car['fuel']}")
            st.write(f"**Core Highlights:** {', '.join(car['specs'])}")
            st.success("🛡️ **Safety Rating:** 5-Star Global NCAP certified crash test score.")
        with tab2:
            downpayment = st.slider("Downpayment (₹)", 100000, car['price'], int(car['price']*0.2), step=50000)
            tenure = st.selectbox("Loan Tenure", ["3 Years", "5 Years", "7 Years"], index=1)
            estimated_emi = (car['price'] - downpayment) / (5 * 12)
            st.info(f"Estimated Monthly EMI: **₹{estimated_emi:,.0f} / month** at 8.5% interest.")
        with tab3:
            st.write("🤖 **Moderator Agent Note:** This vehicle has a 98% consumer satisfaction rating based on recent telemetry across 4,500 active drivers.")
            
        st.markdown("---")
        st.markdown("### Ready to take the next step?")
        c1, c2 = st.columns(2)
        if c1.button("💰 Get Official Quotation", type="primary", use_container_width=True):
            st.session_state.current_page = "quote"
            st.rerun()
        if c2.button("📅 Book a Test Drive", type="secondary", use_container_width=True):
            st.success("Test drive scheduled successfully with your closest Asteron partner dealer!")

    # ----------------------------------------
    # ROUTER: SERVICE JOURNEY & PREDICTIVE MAINTENANCE
    # ----------------------------------------
    elif st.session_state.current_page == "service":
        if st.button("← Back to Dashboard"):
            st.session_state.current_page = "home"
            st.rerun()
            
        st.title("🔧 ASTRA Smart Service & Predictive Maintenance")
        st.success("Connected Vehicle: Asteron V-Max (MH-12-AB-1234)")
        
        st.markdown("### Real-Time Telemetry & Health Diagnostics")
        
        d1, d2, d3 = st.columns(3)
        d1.metric("Brake Pad Integrity", "78% Worn", "-4% this week")
        d2.metric("Battery Health", "94 Optimal", "Stable")
        d3.metric("Engine Oil Quality", "Good", "Next change in 3,000 km")
        
        st.markdown("---")
        st.markdown("### Book Routine or Predictive Service")
        service_type = st.selectbox("Select Service Type", ["Predictive: Front Brake Pad Replacement", "Routine 15,000 km Maintenance", "General Inspection"])
        dealer_loc = st.selectbox("Preferred Service Center", ["Asteron Hub Baner, Pune", "Asteron Service Center Kothrud"])
        
        if st.button("Confirm AI Service Appointment", type="primary"):
            st.balloons()
            st.success(f"Appointment booked for your V-Max at {dealer_loc}! A calendar invite has been sent.")

# ==========================================
# 2. DEALER PORTAL
# ==========================================
elif system_view == "Dealer Portal":
    st.title("🏢 Asteron Dealer Portal (Operations Hub)")
    st.markdown("##### *Manage incoming leads, inventory requests, and test-drive schedules generated by ASTRA.*")
    st.markdown("---")
    
    tab_d1, tab_d2 = st.tabs(["Active Test Drive Leads", "Dealership Inventory"])
    
    with tab_d1:
        st.markdown("#### Live Lead Queue")
        leads_data = {
            "Lead ID": ["LD-8092", "LD-8093", "LD-8094"],
            "Customer": ["Rahul Sharma", "Priya Nair", "Vikram Patel"],
            "Vehicle of Interest": ["Asteron V-Max", "Asteron E-Core", "Asteron Zephyr"],
            "Action Requested": ["Test Drive Booked", "Official Quote Sent", "Inquiry"],
            "Status": ["Pending Confirmation", "Completed", "Follow-up"]
        }
        st.dataframe(pd.DataFrame(leads_data), use_container_width=True)
        
    with tab_d2:
        st.markdown("#### Real-Time Lot Inventory")
        inv_data = {
            "Model": ["Asteron V-Max", "Asteron E-Core", "Asteron Zephyr", "Asteron Apex"],
            "In Stock": [5, 2, 8, 1],
            "In Transit": [3, 4, 2, 2],
            "Status": ["Available", "Low Stock", "Available", "Backordered"]
        }
        st.dataframe(pd.DataFrame(inv_data), use_container_width=True)

# ==========================================
# 3. ASTERON HQ (EXECUTIVE DASHBOARD)
# ==========================================
elif system_view == "Asteron HQ (Executive)":
    st.title("📈 Asteron HQ Executive Dashboard")
    st.markdown("##### *Macro-analytics, AI sentiment tracking, and multi-tenant supply chain visibility.*")
    st.markdown("---")
    
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total Active Leads (ASTRA)", "1,428", "+18% MoM")
    m2.metric("Fleet Predictive Alerts", "42 Resolved", "Zero unplanned failures")
    m3.metric("Customer CSAT Score", "4.8 / 5.0", "+0.2")
    m4.metric("EV Conversion Rate", "34.2%", "+5.1%")
    
    st.markdown("---")
    st.markdown("#### Regional Demand & Sentiment Analysis")
    
    chart_data = pd.DataFrame({
        'Region': ['North Hub', 'South Hub', 'West Hub', 'East Hub'],
        'V-Max': [420, 310, 580, 200],
        'E-Core': [290, 450, 410, 150]
    })
    st.bar_chart(chart_data.set_index('Region'))