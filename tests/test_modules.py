
from modules.segmentation import (
    segment_message,
    reassemble_segments
)

from modules.udp import (
    create_udp_segment,
    verify_udp_segment
)


# Test 1: Segmentation
message = "Hello NetSim Computer Networks!"

segments = segment_message(message, 8)

print("Original Message:", message)
print("Number of Segments:", len(segments))
print("Segments:", segments)


# Test 2: Reassembly
reassembled = reassemble_segments(segments)

print("\nReassembled Message:", reassembled)
print("Reassembly Successful:", reassembled == message)


# Test 3: UDP
udp_segment = create_udp_segment(
    message,
    5000,
    6000
)

print("\nUDP Segment:", udp_segment)

print(
    "Checksum Valid:",
    verify_udp_segment(udp_segment)
)


# Test 4: Corrupted data
udp_segment["payload"] = "Corrupted Message"

print(
    "After Corruption:",
    verify_udp_segment(udp_segment)
)
