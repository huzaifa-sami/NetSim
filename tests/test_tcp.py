
from modules.tcp import (
    tcp_three_way_handshake,
    tcp_data_transfer,
    tcp_connection_termination
)


# Test 1: Three-way handshake
connection = tcp_three_way_handshake()

print("\n===== TCP HANDSHAKE =====")

for event in connection["logs"]:
    print(event)

print("Connection Status:", connection["status"])


# Test 2: Data transfer
message = "Welcome to NetSim TCP Simulation"

transfer = tcp_data_transfer(
    message,
    segment_size=8
)

print("\n===== TCP DATA TRANSFER =====")

for event in transfer["logs"]:
    print(event)

print("Original Message:", message)
print("Received Message:", transfer["received_message"])

print(
    "Data Transfer Successful:",
    message == transfer["received_message"]
)


# Test 3: Connection termination
termination = tcp_connection_termination()

print("\n===== TCP TERMINATION =====")

for event in termination["logs"]:
    print(event)

print("Final Status:", termination["status"])
