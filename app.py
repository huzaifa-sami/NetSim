import time
import random
import streamlit as st
import pandas as pd
from modules.analyzer import calculate_performance
from modules.segmentation import segment_message, reassemble_segments
from modules.udp import create_udp_segment, verify_udp_segment
from modules.rdt import simulate_rdt
from modules.go_back_n import simulate_go_back_n
from modules.selective_repeat import simulate_selective_repeat
from modules.tcp import (
    tcp_three_way_handshake,
    tcp_data_transfer,
    tcp_connection_termination
)
from modules.flow_control import simulate_flow_control
from modules.congestion_control import simulate_congestion_control

st.set_page_config(
    
    page_title="NetSim - Network Analyzer",
    page_icon="🌐",
    layout="wide"
)

st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #f4f7fb;
}

/* Main Heading */
h1 {
    color: #15345b;
    font-weight: 800;
}

/* Sub Headings */
h2, h3 {
    color: #234b75;
    font-weight: 700;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #10243e;
}

[data-testid="stSidebar"] * {
    color: white;
}

/* Sidebar Input Fields */
[data-testid="stSidebar"] input,
[data-testid="stSidebar"] textarea {
    background-color: #dceeff !important;
    color: #10243e !important;
    border: 1px solid #5b91c5 !important;
    border-radius: 8px !important;
}

/* Input Placeholder */
[data-testid="stSidebar"] input::placeholder,
[data-testid="stSidebar"] textarea::placeholder {
    color: #52677f !important;
}

/* Select Box */
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #dceeff !important;
    color: #10243e !important;
    border-radius: 8px !important;
}

/* Selected Dropdown Text */
[data-testid="stSidebar"] [data-baseweb="select"] span {
    color: #10243e !important;
}

/* Number Input */
[data-testid="stSidebar"] [data-testid="stNumberInput"] button {
    color: #10243e !important;
    background-color: #c5def5 !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #1769aa, #254b87);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 22px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #0d477a;
    color: white;
    border: none;
}

/* Metric Cards */
[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #dce5f0;
    box-shadow: 0 3px 10px rgba(0,0,0,0.06);
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #dce5f0;
    border-radius: 10px;
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)



# ===== PROFESSIONAL DASHBOARD HEADER =====

st.markdown("""
<div style="background: linear-gradient(120deg, #10243e, #1769aa);
            padding: 30px;
            border-radius: 15px;
            margin-bottom: 25px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.15);">

<h1 style="color: white; font-size: 38px; margin: 0;">
🌐 NetSim
</h1>

<p style="color: #dceeff; font-size: 17px;">
Transport Layer Protocol Simulator
&amp; Network Communication Analyzer
</p>

<span style="background: white;
             color: #1769aa;
             padding: 7px 15px;
             border-radius: 20px;
             font-size: 13px;
             font-weight: bold;">
NETWORKING PROJECT • LIVE SIMULATOR
</span>

</div>
""", unsafe_allow_html=True)


# ===== PROTOCOL OVERVIEW CARDS =====

st.markdown("""
<style>
.protocol-card {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #dce5f0;
    box-shadow: 0 3px 10px rgba(0,0,0,0.06);
    min-height: 135px;
    margin-bottom: 15px;
}

.protocol-card h3 {
    color: #1769aa;
    font-size: 20px;
    margin-bottom: 10px;
}

.protocol-card p {
    color: #52677f;
    font-size: 14px;
    margin: 0;
}
</style>

<h2 style="color:#15345b;">Dashboard Overview</h2>
<p style="color:#52677f;">Explore the main features of NetSim</p>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="protocol-card">
        <h3>🌐 10 Protocols</h3>
        <p>Multiple transport layer simulations available.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="protocol-card">
        <h3>🔄 Reliable Transfer</h3>
        <p>RDT 1.0, RDT 2.0, RDT 3.0, Go-Back-N and Selective Repeat.</p>
    </div>
    """, unsafe_allow_html=True)

col3, col4 = st.columns(2)

with col3:
    st.markdown("""
    <div class="protocol-card">
        <h3>🔗 TCP Features</h3>
        <p>Handshake, data transfer, flow control and congestion control.</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="protocol-card">
        <h3>📊 Performance Analyzer</h3>
        <p>Transmission statistics, retransmissions and comparison graphs.</p>
    </div>
    """, unsafe_allow_html=True)


# ===== SYSTEM INFORMATION PANEL =====

st.markdown("""
<style>
.system-panel {
    background: linear-gradient(120deg, #e4f1ff, #f5f9ff);
    border-left: 5px solid #1769aa;
    border-radius: 12px;
    padding: 20px;
    margin-top: 10px;
    margin-bottom: 25px;
}

.system-panel h3 {
    color: #15345b;
    margin-top: 0;
}

.system-panel p {
    color: #34516f;
    font-size: 14px;
    margin: 8px 0;
}
</style>

<div class="system-panel">
    <h3>⚙️ System Information</h3>
    <p>🟢 <b>Simulator Status:</b> Ready</p>
    <p>🐍 <b>Simulation Engine:</b> Python</p>
    <p>🌐 <b>Available Protocol Options:</b> 10</p>
    <p>📊 <b>Analysis Mode:</b> Interactive Network Analysis</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.header("Simulation Settings")

protocol = st.sidebar.selectbox(
    "Select Protocol",
    [
        "Segmentation",
        "UDP",
        "RDT 1.0",
        "RDT 2.0",
        "RDT 3.0",
        "Go-Back-N",
        "Selective Repeat",
        "TCP",
        "TCP Flow Control",
        "TCP Congestion Control"
    ]
)

message = st.sidebar.text_area(
    "Enter Message",
    "Hello! Welcome to NetSim Network Simulator."
)

segment_size = st.sidebar.number_input(
    "Segment Size (bytes)",
    min_value=1,
    max_value=1024,
    value=8
)

packet_loss = st.sidebar.slider(
    "Packet Loss (%)",
    0,
    100,
    10
)

corruption = st.sidebar.slider(
    "Packet Corruption (%)",
    0,
    100,
    0
)

window_size = st.sidebar.number_input(
    "Window Size",
    min_value=1,
    max_value=20,
    value=4
)

st.write("### Simulation Control")

if st.button("▶ Run Simulation", type="primary"):

    if not message:
        st.warning("Please enter a message.")

    else:
        st.divider()

        if protocol == "Segmentation":
            segments = segment_message(message, segment_size)
            reconstructed = reassemble_segments(segments)

            st.success("Segmentation completed!")

            st.write("**Original Message:**", message)
            st.write("**Reassembled Message:**", reconstructed)

            st.dataframe(
                pd.DataFrame([
                    {
                        "Segment": i + 1,
                        "Data": part.decode("utf-8"),
                        "Size (bytes)": len(part)
                    }
                    for i, part in enumerate(segments)
                ]),
                use_container_width=True
            )

        elif protocol == "UDP":
            udp_segment = create_udp_segment(
                message,
                5000,
                6000
            )

            st.write("### UDP Segment")
            st.json(udp_segment)

            if verify_udp_segment(udp_segment):
                st.success("UDP Checksum Valid")
            else:
                st.error("UDP Checksum Invalid")

       
       
        elif protocol in ["RDT 1.0", "RDT 2.0", "RDT 3.0"]:
            start_time = time.perf_counter()

            result = simulate_rdt(
                [message],
                version=protocol,
                packet_loss=packet_loss,
                corruption=corruption
            )

            simulation_time = time.perf_counter() - start_time

            st.write("### RDT Results")

            st.metric("Transmissions", result["transmissions"])
            st.metric("Retransmissions", result["retransmissions"])

            st.write("Delivered:", result["delivered_messages"])

            performance = calculate_performance(
                total_packets=1,
                delivered_packets=len(result["delivered_messages"]),
                transmissions=result["transmissions"],
                retransmissions=result["retransmissions"],
                total_data_bytes=len(message.encode("utf-8")),
                simulation_time=simulation_time
            )

            st.write("### 📊 Performance Analysis")

            col1, col2 = st.columns(2)

            col1.metric(
                "Delivery Ratio",
                f"{performance['delivery_ratio']}%"
            )

            col2.metric(
                "Retransmission Rate",
                f"{performance['retransmission_rate']}%"
            )

            col3, col4 = st.columns(2)

            col3.metric(
                "Throughput",
                f"{performance['throughput_bytes_per_second']} Bytes/sec"
            )

            col4.metric(
                "Transmission Efficiency",
                f"{performance['transmission_efficiency']}%"
            )

            col5, col6 = st.columns(2)

            col5.metric(
                "Packet Loss Rate",
                f"{performance['packet_loss_rate']}%"
            )

            col6.metric(
                "Lost Packets",
                performance["lost_packets"]
            )

            st.write("### Event Logs")

            for log in result["logs"]:
                st.text(log)



      
 
        elif protocol == "Go-Back-N":
            messages = [f"Packet {i}" for i in range(1, 9)]

            start_time = time.perf_counter()

            result = simulate_go_back_n(
                messages,
                window_size,
                packet_loss,
                corruption
            )

            simulation_time = max(
                time.perf_counter() - start_time, 1e-9
            )

            st.write("### Go-Back-N Results")

            st.metric("Transmissions", result["transmissions"])
            st.metric("Retransmissions", result["retransmissions"])

            st.write("Delivered:", result["delivered_messages"])

            performance = calculate_performance(
                total_packets=result["total_packets"],
                delivered_packets=len(result["delivered_messages"]),
                transmissions=result["transmissions"],
                retransmissions=result["retransmissions"],
                total_data_bytes=sum(len(m.encode("utf-8")) for m in messages),
                simulation_time=simulation_time
            )

            st.write("### 📊 Performance Analysis")

            col1, col2 = st.columns(2)

            col1.metric(
                "Delivery Ratio",
                f"{performance['delivery_ratio']}%"
            )

            col2.metric(
                "Retransmission Rate",
                f"{performance['retransmission_rate']}%"
            )

            col3, col4 = st.columns(2)

            col3.metric(
                "Throughput",
                f"{performance['throughput_bytes_per_second']} Bytes/sec"
            )

            col4.metric(
                "Transmission Efficiency",
                f"{performance['transmission_efficiency']}%"
            )

            col5, col6 = st.columns(2)

            col5.metric(
                "Packet Loss Rate",
                f"{performance['packet_loss_rate']}%"
            )

            col6.metric(
                "Lost Packets",
                performance["lost_packets"]
            )

            st.write("### Event Logs")

            for log in result["logs"]:
                st.text(log)

        elif protocol == "Selective Repeat":
            messages = [f"Packet {i}" for i in range(1, 9)]

            start_time = time.perf_counter()

            result = simulate_selective_repeat(
                messages,
                window_size,
                packet_loss,
                corruption
            )

            simulation_time = max(
                time.perf_counter() - start_time, 1e-9
            )

            st.write("### Selective Repeat Results")

            st.metric("Transmissions", result["transmissions"])
            st.metric("Retransmissions", result["retransmissions"])

            st.write("Delivered:", result["delivered_messages"])

            performance = calculate_performance(
                total_packets=result["total_packets"],
                delivered_packets=len(result["delivered_messages"]),
                transmissions=result["transmissions"],
                retransmissions=result["retransmissions"],
                total_data_bytes=sum(len(m.encode("utf-8")) for m in messages),
                simulation_time=simulation_time
            )

            st.write("### 📊 Performance Analysis")

            col1, col2 = st.columns(2)

            col1.metric(
                "Delivery Ratio",
                f"{performance['delivery_ratio']}%"
            )

            col2.metric(
                "Retransmission Rate",
                f"{performance['retransmission_rate']}%"
            )

            col3, col4 = st.columns(2)

            col3.metric(
                "Throughput",
                f"{performance['throughput_bytes_per_second']} Bytes/sec"
            )

            col4.metric(
                "Transmission Efficiency",
                f"{performance['transmission_efficiency']}%"
            )

            col5, col6 = st.columns(2)

            col5.metric(
                "Packet Loss Rate",
                f"{performance['packet_loss_rate']}%"
            )

            col6.metric(
                "Lost Packets",
                performance["lost_packets"]
            )

            st.write("### Event Logs")

            for log in result["logs"]:
                st.text(log)


            for log in result["logs"]:
                st.text(log)


st.divider()

st.divider()


st.divider()


st.divider()

st.header("📊 Network Scenario Analysis")

st.write(
    "Evaluate Go-Back-N and Selective Repeat "
    "under three different network conditions."
)

if st.button("Run All Network Scenarios"):

    comparison_messages = [
        f"Packet {i}" for i in range(1, 9)
    ]

    scenarios = [
        {"name": "Low Loss", "loss": 5},
        {"name": "Medium Loss", "loss": 20},
        {"name": "High Loss", "loss": 40}
    ]

    results = []

    for scenario in scenarios:

        rng = random.Random(42)

        channel_plan = [
            [
                {
                    "lost": rng.random() < scenario["loss"] / 100,
                    "corrupted": rng.random() < 0.10
                }
                for _ in range(1000)
            ]
            for _ in comparison_messages
        ]

        gbn_result = simulate_go_back_n(
            comparison_messages,
            window_size=4,
            packet_loss=scenario["loss"],
            corruption=10,
            channel_plan=channel_plan
        )

        sr_result = simulate_selective_repeat(
            comparison_messages,
            window_size=4,
            packet_loss=scenario["loss"],
            corruption=10,
            channel_plan=channel_plan
        )

        results.append({
            "Scenario": scenario["name"],
            "Protocol": "Go-Back-N",
            "Packet Loss (%)": scenario["loss"],
            "Transmissions": gbn_result["transmissions"],
            "Retransmissions": gbn_result["retransmissions"],
            "Delivered": len(gbn_result["delivered_messages"])
        })

        results.append({
            "Scenario": scenario["name"],
            "Protocol": "Selective Repeat",
            "Packet Loss (%)": scenario["loss"],
            "Transmissions": sr_result["transmissions"],
            "Retransmissions": sr_result["retransmissions"],
            "Delivered": len(sr_result["delivered_messages"])
        })

    scenario_df = pd.DataFrame(results)

    st.success("All three network scenarios completed!")

    st.subheader("Scenario Results Table")
    st.dataframe(scenario_df, use_container_width=True)

    st.subheader("Retransmissions by Network Scenario")

    retransmission_chart = scenario_df.pivot(
        index="Scenario",
        columns="Protocol",
        values="Retransmissions"
    )

    st.bar_chart(retransmission_chart)

    st.subheader("Total Transmissions by Scenario")

    transmission_chart = scenario_df.pivot(
        index="Scenario",
        columns="Protocol",
        values="Transmissions"
    )

    st.bar_chart(transmission_chart)

    st.subheader("Delivered Packets")

    delivery_chart = scenario_df.pivot(
        index="Scenario",
        columns="Protocol",
        values="Delivered"
    )

    st.bar_chart(delivery_chart)

