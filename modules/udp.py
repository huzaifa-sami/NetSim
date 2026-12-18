
def calculate_checksum(data):
    """
    Calculate a simple 16-bit one's complement checksum.
    """

    if isinstance(data, str):
        data = data.encode("utf-8")

    if len(data) % 2 == 1:
        data += b"\x00"

    total = 0

    for i in range(0, len(data), 2):
        word = (data[i] << 8) + data[i + 1]
        total += word

        # Handle carry
        total = (total & 0xFFFF) + (total >> 16)

    return (~total) & 0xFFFF


def create_udp_segment(message, source_port, destination_port):
    """
    Create a simplified UDP segment.
    """

    payload = message.encode("utf-8")

    udp_length = 8 + len(payload)

    checksum = calculate_checksum(payload)

    return {
        "source_port": source_port,
        "destination_port": destination_port,
        "length": udp_length,
        "checksum": checksum,
        "payload": message
    }


def verify_udp_segment(segment):
    """
    Verify whether the payload checksum is valid.
    """

    calculated = calculate_checksum(segment["payload"])

    return calculated == segment["checksum"]
