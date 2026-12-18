
from modules.selective_repeat import simulate_selective_repeat


messages = [
    "Packet 0",
    "Packet 1",
    "Packet 2",
    "Packet 3",
    "Packet 4",
    "Packet 5",
    "Packet 6",
    "Packet 7"
]

result = simulate_selective_repeat(
    messages,
    window_size=4,
    packet_loss=25,
    corruption=10
)

print("\n===== SELECTIVE REPEAT SIMULATION =====")

print("Original Messages:", messages)

print("Delivered Messages:", result["delivered_messages"])

print("Total Packets:", result["total_packets"])

print("Transmissions:", result["transmissions"])

print("Retransmissions:", result["retransmissions"])

print("\n===== EVENT LOG =====")

for event in result["logs"]:
    print(event)

print("\n===== VERIFICATION =====")

print(
    "All Messages Delivered:",
    result["delivered_messages"] == messages
)
