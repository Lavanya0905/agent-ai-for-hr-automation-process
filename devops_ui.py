import streamlit as st
import requests
from datetime import datetime
import os
import json
from pathlib import Path





API_BASE = os.getenv("API_BASE", "http://127.0.0.1:8000")
# ================== SIMPLE LOGIN WITH JSON USERS =====================

USERS_FILE = Path(__file__).with_name("devops_users.json")


def load_users():
    """Load users from devops_users.json"""
    if USERS_FILE.exists():
        try:
            with open(USERS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    return data
        except Exception as e:
            st.error(f"Error reading users file: {e}")
    return []


def verify_user(username: str, password: str) -> bool:
    """Check if username/password exists in JSON users."""
    users = load_users()
    for user in users:
        if (
            user.get("username", "").strip().lower() == username.strip().lower()
            and user.get("password") == password
        ):
            return True
    return False


if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False
    st.session_state["username"] = ""


def show_login_page():
    st.markdown(
        """
        <div style="text-align:center; margin-top:60px;">
            <h1 style="color:#ffffff; font-size:34px; margin-bottom:6px;">
                🛡️ DevOps Automation Portal
            </h1>
            <p style="color:#d0e2ff; font-size:14px; margin-bottom:24px;">
                Please login to access the DevOps dashboard.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_left, col_center, col_right = st.columns([1, 2, 1])
    with col_center:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login")

            if submitted:
                if verify_user(username, password):
                    st.session_state["logged_in"] = True
                    st.session_state["username"] = username
                    st.success("Login successful! Loading portal...")
                else:
                    st.error("Invalid username or password")


# If user is NOT logged in → show login & stop the rest of the app
if not st.session_state["logged_in"]:
    # Dark background for login page only
    st.markdown(
        """
        <style>
        html, body, .stApp { background-color: #061228 !important; }
        </style>
        """,
        unsafe_allow_html=True,
    )
    show_login_page()
    st.stop()

# ================== END LOGIN WITH JSON USERS =====================



# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="DevOps Automation Portal",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -------------------------------------------------
# GLOBAL CSS – DARK OUTSIDE, WHITE CENTER
# -------------------------------------------------
st.markdown(
    """
    <style>
    /* Outer background */
    html, body, .stApp {
        background-color: #061228 !important;
    }

    /* Main content panel (center) */
    .block-container {
        background-color: #ffffff !important;
        padding: 2rem 2.5rem !important;
        border-radius: 16px;
        box-shadow: 0 2px 12px rgba(0,0,0,0.35);
    }

    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: #020b1b !important;
        border-right: 1px solid #0f1f3d;
        padding-top: 1.5rem;
    }
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] h4,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] label {
        color: #ffffff !important;
    }

    /* Sidebar dropdowns + inputs: white bg, black text */
    section[data-testid="stSidebar"] div[data-baseweb="select"] > div {
        background-color: #ffffff !important;
        color: #000000 !important;
        border-radius: 6px !important;
    }
    section[data-testid="stSidebar"] input {
        background-color: #ffffff !important;
        color: #000000 !important;
    }
    div[role="listbox"] div[role="option"] {
        background-color: #ffffff !important;
        color: #000000 !important;
    }

    /* Buttons */
    .stButton>button {
        background-color: #0052cc !important;
        color: white !important;
        padding: 0.5rem 1.2rem;
        border-radius: 5px;
        border: none;
        font-weight: 600;
    }
    .stButton>button:hover {
        background-color: #003f9e !important;
    }

    /* Metric cards: dark tiles on white panel */
    div[data-testid="stMetric"] {
        background-color: #0f1f3d !important;
        padding: 1rem !important;
        border-radius: 8px !important;
        color: #ffffff !important;
        box-shadow: 0 0 4px rgba(0,0,0,0.35) !important;
    }
    div[data-testid="stMetric"] * {
        color: #ffffff !important;
    }

    /* Tabs */
    button[data-baseweb="tab"] {
        background-color: #e5e7eb !important;
        color: #111827 !important;
        border-radius: 0px !important;
        border-bottom: 2px solid transparent !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        border-bottom: 2px solid #2563eb !important;
        background-color: #ffffff !important;
        color: #111827 !important;
        font-weight: 700 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# -------------------------------------------------
# BIG CENTERED TITLE BAR (INSIDE WHITE PANEL)
# -------------------------------------------------
st.markdown(
    f"""
    <div style="
        background-color:#003a70;
        padding:14px 24px;
        border-radius:12px;
        margin-bottom:18px;
        text-align:center;
    ">
        <div style="font-size:32px;font-weight:700;color:#ffffff;">
            DevOps Automation Portal
        </div>
        <div style="font-size:13px;color:#dbeafe;margin-top:4px;">
            Intelligent Ops & Incident Automation • Live Service Health • {datetime.now().strftime("%d %b %Y")}
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# -------------------------------------------------
# SIDEBAR CONTROLS
# -------------------------------------------------
st.sidebar.title("🧭 Navigation")
st.sidebar.subheader("DevOps Control Panel")

service_name = st.sidebar.selectbox(
    "Service",
    [
        "auth-service",
        "payment-service",
        "orders-service",
        "inventory-service",
        "notification-service",
        "analytics-service",
    ],
    index=1,
)
environment = st.sidebar.selectbox(
    "Environment",
    ["production", "staging", "dev"],
    index=0,
)
st.sidebar.markdown("---")
run_check = st.sidebar.button("🔍 Run Health Check")
st.sidebar.markdown("<div style='margin-top: 10px;'></div>", unsafe_allow_html=True)
st.sidebar.write(f"Logged in as: **{st.session_state.get('username', '')}**")
if st.sidebar.button("Logout"):
    st.session_state["logged_in"] = False
    st.session_state["username"] = ""
    st.rerun()



# -------------------------------------------------
# SESSION STATE DEFAULTS
# -------------------------------------------------
if "analysis" not in st.session_state:
    st.session_state["analysis"] = None
    st.session_state["service_name"] = None
    st.session_state["environment"] = None
    st.session_state["auto_result"] = None
    st.session_state["latest_metrics"] = None

# -------------------------------------------------
# RUN HEALTH CHECK: AUTO-METRICS + ANALYZE
# -------------------------------------------------
if run_check:
    try:
        # 1) Fetch auto metrics from backend
        metrics_resp = requests.get(
            f"{API_BASE}/devops/auto-metrics",
            params={"service_name": service_name, "environment": environment},
        )
        metrics_resp.raise_for_status()
        metrics = metrics_resp.json()
        st.session_state["latest_metrics"] = metrics

        # 2) Call /devops/analyze
        analyze_payload = {
            "service_name": metrics["service_name"],
            "environment": metrics["environment"],
            "cpu_usage": metrics["cpu_usage"],
            "error_rate": metrics["error_rate"],
            "latency_ms": metrics["latency_ms"],
            "recent_deploy": metrics["recent_deploy"],
        }
        resp = requests.post(f"{API_BASE}/devops/analyze", json=analyze_payload)
        resp.raise_for_status()
        data = resp.json()

        st.session_state["analysis"] = data
        st.session_state["service_name"] = metrics["service_name"]
        st.session_state["environment"] = metrics["environment"]
        st.session_state["auto_result"] = None

        # 3) Auto-execute safe action if AUTO_EXECUTE
        if data["action_required"] == "AUTO_EXECUTE":
            auto_payload = {
                "service_name": metrics["service_name"],
                "environment": metrics["environment"],
                "action": "auto",
            }
            auto_resp = requests.post(f"{API_BASE}/devops/action", json=auto_payload)
            auto_resp.raise_for_status()
            st.session_state["auto_result"] = auto_resp.json()

    except Exception as e:
        st.error(f"Error while fetching metrics or analyzing: {e}")

analysis = st.session_state.get("analysis")
latest_metrics = st.session_state.get("latest_metrics")
auto_result = st.session_state.get("auto_result")

# -------------------------------------------------
# TOP STATUS BANNERS (if we have analysis)
# -------------------------------------------------
st.subheader("Service Health Overview")

if analysis and latest_metrics:
    # Green banner – health check
    st.markdown(
        f"""
        <div style="
            background:#14532d;
            border-radius:6px;
            padding:0.6rem 0.9rem;
            margin-bottom:0.4rem;
            border:1px solid #16a34a;
            color:#ecfdf5;
            font-size:14px;">
            ✅ Health check completed for <strong>{latest_metrics['service_name']}</strong> in
            <strong>{latest_metrics['environment']}</strong>.
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Blue banner – auto action (if any)
    if analysis["action_required"] == "AUTO_EXECUTE" and auto_result:
        st.markdown(
            f"""
            <div style="
                background:#1d4ed8;
                border-radius:6px;
                padding:0.6rem 0.9rem;
                margin-bottom:0.8rem;
                border:1px solid #2563eb;
                color:#e0edff;
                font-size:14px;">
                💡 Safe auto action executed automatically (AUTO_EXECUTE). Status: {auto_result['status']}.
            </div>
            """,
            unsafe_allow_html=True,
        )
else:
    st.info("Use the **Run Health Check** button in the left panel to analyze a service.")

# -------------------------------------------------
# TABS
# -------------------------------------------------
metrics_tab, analysis_tab, actions_tab, logs_tab = st.tabs(
    ["📊 Metrics", "🧠 AI Analysis", "⚡ Actions", "📝 Logs"]
)

# -------------------------------------------------
# METRICS TAB
# -------------------------------------------------
with metrics_tab:
    st.markdown("### Live Service Metrics")

    if latest_metrics:
        top_cols = st.columns(4)
        top_cols[0].metric("Service", latest_metrics["service_name"])
        top_cols[1].metric("Environment", latest_metrics["environment"])
        top_cols[2].metric("Recent Deploy", "Yes" if latest_metrics["recent_deploy"] else "No")
        top_cols[3].metric("Last Refreshed", datetime.now().strftime("%H:%M:%S"))

        m1, m2, m3 = st.columns(3)
        m1.metric("CPU Usage (%)", latest_metrics["cpu_usage"])
        m2.metric("Error Rate (%)", latest_metrics["error_rate"])
        m3.metric("Latency (ms)", latest_metrics["latency_ms"])
    else:
        st.info("No metrics yet. Run a health check first.")

# -------------------------------------------------
# ANALYSIS TAB
# -------------------------------------------------
with analysis_tab:
    st.markdown("### AI Health Assessment")

    if analysis:
        st.markdown("#### Summary")
        st.write(analysis["summary"])

        c1, c2, c3 = st.columns(3)
        c1.metric("Risk Score", analysis["risk_score"])
        c2.metric("Risk Level", analysis["risk_level"])
        c3.metric("Action Required", analysis["action_required"])

        st.markdown("#### AI Recommendation")
        st.write(analysis["ai_recommendation"])

        if analysis["action_required"] == "AUTO_EXECUTE" and auto_result:
            st.markdown("#### Auto Execution Result")

            # Green status bar
            st.markdown(
                f"""
                <div style="
                    background:#14532d;
                    border-radius:6px;
                    padding:0.6rem 0.9rem;
                    margin-bottom:0.4rem;
                    border:1px solid #16a34a;
                    color:#ecfdf5;
                    font-size:14px;">
                    <strong>Status:</strong> {auto_result['status']}
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Blue message bar
            st.markdown(
                f"""
                <div style="
                    background:#1d4ed8;
                    border-radius:6px;
                    padding:0.6rem 0.9rem;
                    border:1px solid #2563eb;
                    color:#e0edff;
                    font-size:14px;">
                    <strong>Message:</strong> {auto_result['message']}
                </div>
                """,
                unsafe_allow_html=True,
            )
    else:
        st.info("No analysis yet. Run a health check first.")

# -------------------------------------------------
# ACTIONS TAB
# -------------------------------------------------
with actions_tab:
    st.markdown("### Approve or Execute Actions")

    if not analysis:
        st.info("Run a health check first to see available actions.")
    else:
        action_required = analysis["action_required"]

        if action_required == "AUTO_EXECUTE":
            st.info(
                "Risk is LOW/MEDIUM. A safe auto action has already been executed. "
                "No manual action is required."
            )

        elif action_required == "WAITING_APPROVAL":
            st.warning(
                "Risk is MEDIUM/HIGH. Manual approval is required. "
                "Choose the action you want to execute."
            )

            reco = analysis["ai_recommendation"].lower()
            default_action = "investigate"
            if "restart" in reco:
                default_action = "restart"
            elif "scale" in reco:
                default_action = "scale"

            options = ["restart", "scale", "investigate", "auto"]
            default_index = options.index(default_action)

            chosen_action = st.selectbox(
                "Select action to approve:",
                options,
                index=default_index,
                help="Choose what you want the system to do.",
            )

            if st.button("✅ Approve & Execute"):
                action_payload = {
                    "service_name": st.session_state["service_name"],
                    "environment": st.session_state["environment"],
                    "action": chosen_action,
                }
                try:
                    resp = requests.post(f"{API_BASE}/devops/action", json=action_payload)
                    resp.raise_for_status()
                    result = resp.json()
                    st.success(f"Status: {result['status']}")
                    st.info(f"Message: {result['message']}")
                except Exception as e:
                    st.error(f"Error while calling /devops/action: {e}")

        elif action_required == "BLOCKED":
            st.error(
                "Risk is CRITICAL. Dangerous actions like restart/scale are blocked. "
                "You can only perform safe actions."
            )

            chosen_action = st.selectbox(
                "Allowed actions:",
                ["investigate", "auto"],
                help="Only safe actions are allowed for CRITICAL risk.",
            )

            if st.button("⚠️ Execute Safe Action"):
                action_payload = {
                    "service_name": st.session_state["service_name"],
                    "environment": st.session_state["environment"],
                    "action": chosen_action,
                }
                try:
                    resp = requests.post(f"{API_BASE}/devops/action", json=action_payload)
                    resp.raise_for_status()
                    result = resp.json()
                    st.success(f"Status: {result['status']}")
                    st.info(f"Message: {result['message']}")
                except Exception as e:
                    st.error(f"Error while calling /devops/action: {e}")
        else:
            st.write("Unknown action_required value. Nothing to execute.")

# -------------------------------------------------
# LOGS TAB
# -------------------------------------------------
with logs_tab:
    st.markdown("### Recent Action Logs")

    try:
        logs_resp = requests.get(f"{API_BASE}/devops/logs", params={"limit": 15})
        logs_resp.raise_for_status()
        logs = logs_resp.json()
        if logs:
            st.dataframe(logs, use_container_width=True)
        else:
            st.write("No actions logged yet.")
    except Exception as e:
        st.error(f"Error loading logs: {e}")
