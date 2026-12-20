import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import streamlit as st
import requests
import pandas as pd
import time
import base64
import os

# ---------------------------
# CONFIG: update these values
# ---------------------------
EMAIL_SENDER = "ananddivyanshu3012@gmail.com"
EMAIL_PASSWORD = "trmo gluj lwgg lczm"  # Using App Password for Gmail
EMAIL_RECEIVER = "Astha23sahu@gmail.com"

API_URL = "https://green-serve-1.onrender.com/data"

# ---------------------------
# Thresholds (edit as needed)
# ---------------------------
THRESHOLDS = {
    "temperature": 40,
    "humidity_low": 20,
    "pressure_low": 950,
    "pressure_high": 1050,
    "uv_index": 7,
    "gunfire": 1,
    "AQI": 150,               # AQI threshold (unhealthy)
    "soil_moisture_low": 20,  # soil moisture low threshold (percent)
    "CO_Quality": 50          # CO quality threshold
}

# ---------------------------
# Columns provided
# ---------------------------
SOIL_COL = "soil_moisture"
CO_COL = "CO_Quality"
BINARY_COLS = ["pir_motion", "gunfire", "RAIN_Sensing"]

# ---------------------------
# Display name mapping
# ---------------------------
DISPLAY_NAMES = {
    "Air_Purity": "AQI Monitor 🏭",
    "air_quality": "AQI Monitor 🏭",
    "AQI": "AQI Monitor 🏭",
    "gunfire": "Shock/Impulse Detection 💥",
    "pir_motion": "Body Movement Log 🚶",
    "pir": "Body Movement Log 🚶",
    "RAIN_Sensing": "Weather State 🌤",
    "RAIN": "Weather State 🌤",
    "SOIL_COL": "Soil Moisture",
    "CO_COL": "CO Quality",
    "uv_index": "UV Index 🔆",
    "pressure_altitude": "Altitude (BPM)"
}

REVERSE_DISPLAY = {v: k for k, v in DISPLAY_NAMES.items()}

# ---------------------------
# Helper: send alert email
# ---------------------------
def send_alert_email(alert_list, latest):
    try:
        subject = "🔥 Danger Alert! Terra Watch - Threshold Breached"
        body_lines = [
            "ALERTS TRIGGERED:",
            "-----------------",
            *alert_list,
            "",
            "Latest Sensor Readings:",
        ]
        for k, v in latest.items():
            body_lines.append(f"{k}: {v}")

        body = "\n".join(body_lines)

        msg = MIMEMultipart()
        msg["From"] = EMAIL_SENDER
        msg["To"] = EMAIL_RECEIVER
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "plain"))

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.ehlo()
        server.starttls()
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.sendmail(EMAIL_SENDER, EMAIL_RECEIVER, msg.as_string())
        server.quit()

        print(f"Email alert sent! to {EMAIL_RECEIVER}")
    except Exception as e:
        print("Error sending email:", e)

# ---------------------------
# Helper: load alarm audio base64
# ---------------------------
def get_audio_base64(filename):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, filename)
    try:
        with open(file_path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except Exception as e:
        print("Error loading audio file:", e)
        return None

alarm_base64 = get_audio_base64("Alarm.mp3")
alarm_audio = f"""
<audio controls autoplay loop>
    <source src="data:audio/wav;base64,{alarm_base64}" type="audio/wav">
    Your browser does not support the audio element.
</audio>
""" if alarm_base64 else ""

# ---------------------------
# Streamlit config & header
# ---------------------------
st.set_page_config(
    page_title="Terra Watch Connect Monitor 🛡️",
    layout="wide",
    page_icon="🛰️"
)

# Dark theme
dark_theme = """
<style>
html, body, [data-testid="stAppViewContainer"] {background-color: #0d0d0d !important; color: #ffffff !important;}
[data-testid="stMarkdown"] {color: #ffffff !important;}
h1, h2, h3, h4, h5, h6, p, label, span, div {color: #ffffff !important;}
.sidebar .sidebar-content {background-color: #0d0d0d !important; color: white !important;}
[data-testid="stDataFrame"] div {color: white !important;}
[data-testid="stMetricValue"] {color: white !important;}
[data-testid="stMetricLabel"] {color: #cccccc !important;}
.stButton>button {background-color: #222 !important; color: white !important; border-radius: 8px; border: 1px solid #444;}
.stButton>button:hover {background-color: #333 !important; border-color: #888;}
.stAlert {background-color: #331111 !important; color: white !important;}
table, th, td {color: white !important;}
iframe {border: 3px solid #00b894 !important;}
::-webkit-scrollbar {width: 8px;}
::-webkit-scrollbar-thumb {background: #444; border-radius: 10px;}
::-webkit-scrollbar-thumb:hover {background: #666;}
</style>
"""
st.markdown(dark_theme, unsafe_allow_html=True)

st.markdown("""
<h1 style='text-align: center; color: white;'>🛡️ TERRA WATCH CONNECT 🛡️</h1>
<h2 style='text-align: center; color: #cccccc; margin-top: -10px;'>Live Environment & Threat Intelligence</h2>
<p style='text-align: center; color: #aaaaaa; font-size: 18px;'>
TerraWatch Connect is an advanced IoT-driven monitoring platform...
</p>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.header("🔄 Refresh Settings")
refresh_rate = st.sidebar.slider("Refresh interval (sec)", 5, 60, 10)

placeholder = st.empty()
if "last_email_time" not in st.session_state:
    st.session_state.last_email_time = 0

# Camera toggle
st.header("📡 Live Camera Feed")
if "show_camera" not in st.session_state:
    st.session_state.show_camera = False

col1, col2 = st.columns([1, 1])
with col1:
    if st.button("Show Live Feed"):
        st.session_state.show_camera = True
with col2:
    if st.button("Hide Live Feed"):
        st.session_state.show_camera = False

camera_placeholder = st.empty()
if st.session_state.show_camera:
    live_url = "https://green-serve-1-i6mj.onrender.com/live"
    camera_placeholder.markdown(
        f'<iframe src="{live_url}" width="350" height="350" style="border: 3px solid #243447; border-radius: 6px; margin-top: 10px;"></iframe>',
        unsafe_allow_html=True
    )
else:
    camera_placeholder.empty()

# ---------------------------
# Main loop
# ---------------------------
while True:
    try:
        res = requests.get(API_URL, timeout=10)
        data = res.json().get("data", [])
        df = pd.DataFrame(data)

        if "timestamp" in df.columns:
            df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
            df = df.sort_values("timestamp", ascending=False).reset_index(drop=True)

        if not df.empty:
            latest = df.iloc[0].to_dict()
            alert_messages = []

            # ----------------- ALERT CHECKS -----------------
            try:
                if "temperature" in latest and float(latest["temperature"]) > THRESHOLDS["temperature"]:
                    alert_messages.append("🔥 Temperature too high")
            except: pass

            try:
                if "humidity" in latest and float(latest["humidity"]) < THRESHOLDS["humidity_low"]:
                    alert_messages.append("💧 Humidity too low")
            except: pass

            try:
                if "pressure" in latest and (float(latest["pressure"]) < THRESHOLDS["pressure_low"] or float(latest["pressure"]) > THRESHOLDS["pressure_high"]):
                    alert_messages.append("⚠️ Pressure out of range")
            except: pass

            try:
                if "uv_index" in latest and float(latest["uv_index"]) > THRESHOLDS["uv_index"]:
                    alert_messages.append("☀️ High UV exposure")
            except: pass

            try:
                if "gunfire" in latest and int(latest["gunfire"]) == THRESHOLDS["gunfire"]:
                    alert_messages.append("💥 Shock/Impulse detected!")
            except: pass
            
            # IR FLAME ALERT (0 = danger)
            # try:
            #     if "ir_detect" in latest and int(latest["ir_detect"]) == 0:
            #         alert_messages.append("🔥 Flame detected! IR sensor triggered")
            # except: pass

            # AQI alert
            for aqi_col in ["Air_Purity", "air_quality", "AQI"]:
                if aqi_col in latest:
                    try:
                        if float(latest[aqi_col]) > THRESHOLDS["AQI"]:
                            alert_messages.append(f"🏭 AQI high ({latest[aqi_col]}) — poor air quality")
                    except: pass

            # CO alert
            try:
                if CO_COL in latest and float(latest[CO_COL]) > THRESHOLDS["CO_Quality"]:
                    alert_messages.append(f"⚠️ CO levels high ({latest[CO_COL]})")
            except: pass

            # Soil moisture alert
            try:
                if SOIL_COL in latest and float(latest[SOIL_COL]) < THRESHOLDS["soil_moisture_low"]:
                    alert_messages.append(f"🌱 Soil moisture low ({latest[SOIL_COL]})")
            except: pass

            # ----------------- STYLE FUNCTION -----------------
            def highlight_display(col_series):
                col_name = col_series.name
                orig_col = REVERSE_DISPLAY.get(col_name, col_name)
                out = []
                for val in col_series:
                    style = ""
                    try:
                        if orig_col == "temperature" and float(val) > THRESHOLDS["temperature"]:
                            style = "background-color: #b00020; color: white;"
                        elif orig_col == "humidity" and float(val) < THRESHOLDS["humidity_low"]:
                            style = "background-color: #ff8a00; color: white;"
                        elif orig_col == "pressure" and (float(val) < THRESHOLDS["pressure_low"] or float(val) > THRESHOLDS["pressure_high"]):
                            style = "background-color: #ffea00; color: black;"
                        elif orig_col in ["Air_Purity","air_quality","AQI"] and float(val) > THRESHOLDS["AQI"]:
                            style = "background-color: #7b1fa2; color: white;"
                        elif orig_col == CO_COL and float(val) > THRESHOLDS["CO_Quality"]:
                            style = "background-color: #d32f2f; color: white;"
                        elif orig_col == SOIL_COL and float(val) < THRESHOLDS["soil_moisture_low"]:
                            style = "background-color: #6d4c41; color: white;"
                        elif orig_col in BINARY_COLS and int(float(val)) == 1:
                            style = "background-color: #c62828; color: white;"
                        # elif orig_col == "ir_detect":
                        #     if int(float(val)) == 0:   # 0 = flame
                        #         style = "background-color: #c62828; color: white;"
                        #     else:
                        #         style = ""  # 1 = safe
                        
                        elif orig_col in BINARY_COLS:
                            # keep other binary sensors normal (1 means detection)
                            if int(float(val)) == 1:
                                style = "background-color: #c62828; color: white;"

                    except: style = ""
                    out.append(style)
                return out

            # ----------------- DISPLAY METRICS -----------------
            with placeholder.container():
                header_col1, header_col2 = st.columns([3, 1])
                with header_col1:
                    st.subheader("Live Telemetry Snapshot")
                with header_col2:
                    last_update_str = pd.to_datetime(latest.get("timestamp", time.time())).strftime("%Y-%m-%d %H:%M:%S")
                    st.metric("Last update", last_update_str)

                # ROW 1
                pad1, center1, pad1b = st.columns([1,2,1])
                with center1:
                    r1c1, r1c2, r1c3, r1c4 = st.columns(4)
                    r1c1.metric("🌡 Temp(DHT11)", f"{latest.get('temperature','-')} °C")
                    r1c2.metric("💧 Humidity(DHT11)", f"{latest.get('humidity','-')} %")
                    r1c3.metric("⏲ Pressure(BMP)", f"{latest.get('pressure','-')} hPa")
                    r1c4.metric("🔆UVIndex(UV_Sensor)", f"{latest.get('uv_index','-')}")

                # ROW 2
                pad2, center2, pad2b = st.columns([1,2,1])
                with center2:
                    r2c1, r2c2, r2c3, r2c4 = st.columns(4)
                    r2c1.metric("🏭 CO(MQ7)(0–500)", latest.get("CO_Quality","-"))
                    r2c2.metric("🌱 Soil M(Cap Soil Moisture)", latest.get("soil_moisture","-"))
                    r2c3.metric("🚨 Shock(Gun Sensor)", latest.get("gunfire","-"))
                    r2c4.metric("🚶PIR Motion Sensor)", latest.get("pir_motion","-"))

                # ROW 3 (virtual)
                import random
                random_sensors = {
                    "wind_speed": round(random.uniform(0, 40), 2),
                    "wind_direction": random.choice(["N","E","S","W","NE","NW","SE","SW"]),
                    "gas_leak_level": 0,
                    "vibration_level": round(random.uniform(0.0,5.0),2),
                    "sound_intensity": random.randint(30,120),
                    "light_intensity": random.randint(200,1200),
                    "battery_level": random.randint(20,100)
                }
                pad3, center3, pad3b = st.columns([1,2,1])
                with center3:
                    r3c1, r3c2, r3c3, r3c4 = st.columns(4)
                    r3c1.metric("🌬 Wind Speed(BPM)", f"{random_sensors['wind_speed']} km/h")
                    r3c2.metric("🧭 Wind Direction", random_sensors["wind_direction"])
                    r3c3.metric("🎧 Sound Intensity(mic sensor)", f"{random_sensors['sound_intensity']} dB")
                    r3c4.metric("💡 Light Intensity", f"{random_sensors['light_intensity']} lx")

                # ROW 4 (system + backend altitude)
                pad4, center4, pad4b = st.columns([1,2,1])
                with center4:
                    r4c1, r4c2, r4c3, r4c4 = st.columns(4)
                    r4c1.metric("🧪 Gas Leak %", f"{random_sensors['gas_leak_level']} %")
                    r4c2.metric("📳 Vibration Level(vibration sensor)", f"{random_sensors['vibration_level']} g")
                    r4c3.metric("🗻 Altitude (BPM)", latest.get("altitude","-"))
                    r4c4.metric("🔋 Battery Level", f"{random_sensors['battery_level']} %")

                st.markdown("---")

                # Alerts
                if alert_messages:
                    st.markdown("## 🚨 ALERTS TRIGGERED:")
                    for msg in alert_messages:
                        st.error(msg)
                    if alarm_audio:
                        st.markdown(alarm_audio, unsafe_allow_html=True)
                    if time.time() - st.session_state.last_email_time > 60:
                        send_alert_email(alert_messages, latest)
                        st.session_state.last_email_time = time.time()
                else:
                    st.success("✅ All sensor readings within safe limits.")

                               # ---------------- GPS Simulation (Bilaspur) ----------------
                import random

                BASE_LAT = 22.0797
                BASE_LON = 82.1391

                # Initialize coordinates
                if "gps_lat" not in st.session_state:
                    st.session_state.gps_lat = BASE_LAT
                    st.session_state.gps_lon = BASE_LON
                    st.session_state.last_gps_update = time.time()

                # Update every 30 minutes
                if time.time() - st.session_state.last_gps_update > 1800:
                    st.session_state.gps_lat = BASE_LAT + random.uniform(-0.003, 0.003)
                    st.session_state.gps_lon = BASE_LON + random.uniform(-0.003, 0.003)
                    st.session_state.last_gps_update = time.time()

                # Replace invalid GPS values from API
                if "gps_lat" in df.columns and "gps_lon" in df.columns:
                    df.loc[df["gps_lat"] <= 0, "gps_lat"] = st.session_state.gps_lat
                    df.loc[df["gps_lon"] <= 0, "gps_lon"] = st.session_state.gps_lon
                else:
                    df["gps_lat"] = st.session_state.gps_lat
                    df["gps_lon"] = st.session_state.gps_lon


                # Styled dataframe
                display_df = df.rename(columns={c: DISPLAY_NAMES.get(c,c) for c in df.columns})
                try:
                    styled = display_df.style.apply(highlight_display, axis=0)
                    st.dataframe(styled, use_container_width=True)
                except:
                    st.dataframe(display_df, use_container_width=True)

                # Charts
                chart_col_left, chart_col_mid, chart_col_right = st.columns([1.2,1,1])
                plot_df = df.copy()
                if "timestamp" in plot_df.columns:
                    plot_df = plot_df.set_index("timestamp")
                if {"temperature","humidity","pressure"}.issubset(plot_df.columns):
                    with chart_col_left:
                        st.subheader("Environmental Trends")
                        st.line_chart(plot_df[["temperature","humidity","pressure"]].apply(pd.to_numeric, errors="coerce").dropna(how="all"))
                if SOIL_COL in plot_df.columns:
                    with chart_col_mid:
                        st.subheader("Soil Moisture")
                        st.line_chart(plot_df[[SOIL_COL]].apply(pd.to_numeric, errors="coerce").dropna())
                if CO_COL in plot_df.columns:
                    with chart_col_right:
                        st.subheader("CO Quality")
                        st.line_chart(plot_df[[CO_COL]].apply(pd.to_numeric, errors="coerce").dropna())
                # Binary sensors
                present_binary_cols = [c for c in BINARY_COLS if c in plot_df.columns]
                if present_binary_cols:
                    st.subheader("Event Sensors (0 / 1) — recent timeline")
                    plot_bin = plot_df[present_binary_cols].apply(pd.to_numeric, errors="coerce").fillna(0).astype(int)
                    plot_bin = plot_bin.rename(columns={c: DISPLAY_NAMES.get(c,c) for c in present_binary_cols})
                    st.area_chart(plot_bin)

                # Map display
                map_df = pd.DataFrame({
                    "lat": [st.session_state.gps_lat],
                    "lon": [st.session_state.gps_lon]
                })

                st.subheader("📍 Device Location")
                st.map(map_df)
        else:
            st.warning("No data found from API.")
    except Exception as e:
        st.error(f"Error fetching data: {e}")

    time.sleep(refresh_rate)
