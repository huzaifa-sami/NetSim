
from modules.flow_control import simulate_flow_control


messages = [
    "Packet 1",
    "Packet 2",
    "Packet 3",
    "Packet 4",
    "Packet 5",
    "Packet 6",
    "Packet 7"
]

result = simulate_flow_control(
    messages,
    receiver_capacity=3
)

print("\n===== TCP FLOW CONTROL =====")

print("Original Messages:", messages)

print("Delivered Messages:", result["delivered_messages"])

print("Total Packets:", result["total_packets"])

print("\n===== EVENT LOG =====")

for event in result["logs"]:
    print(event)

print("\n===== VERIFICATION =====")

print(
    "All Messages Delivered:",
    result["delivered_messages"] == messages
)
