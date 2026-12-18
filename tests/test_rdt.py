
from modules.rdt import simulate_rdt


messages = [
    "Hello Receiver",
    "NetSim Project",
    "Reliable Data Transfer"
]

# Test 1: RDT 1.0
result1 = simulate_rdt(
    messages,
    version="RDT 1.0"
)

print("\n===== RDT 1.0 =====")
print("Delivered:", result1["delivered_messages"])
print("Transmissions:", result1["transmissions"])


# Test 2: RDT 2.0
result2 = simulate_rdt(
    messages,
    version="RDT 2.0",
    corruption=30
)

print("\n===== RDT 2.0 =====")
print("Delivered:", result2["delivered_messages"])
print("Retransmissions:", result2["retransmissions"])


# Test 3: RDT 3.0
result3 = simulate_rdt(
    messages,
    version="RDT 3.0",
    packet_loss=20,
    corruption=20,
    ack_loss=20
)

print("\n===== RDT 3.0 =====")
print("Delivered:", result3["delivered_messages"])
print("Transmissions:", result3["transmissions"])
print("Retransmissions:", result3["retransmissions"])

print("\n===== RDT 3.0 EVENT LOG =====")

for event in result3["logs"]:
    print(event)
