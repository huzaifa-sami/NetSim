
def tcp_three_way_handshake():
    """
    Simulate TCP three-way handshake.
    """

    logs = []

    logs.append("Client: Sending SYN")
    logs.append("Server: SYN received")

    logs.append("Server: Sending SYN-ACK")
    logs.append("Client: SYN-ACK received")

    logs.append("Client: Sending ACK")
    logs.append("Server: ACK received")

    logs.append("TCP Connection Established")

    return {
        "status": "ESTABLISHED",
        "logs": logs
    }


def tcp_data_transfer(message, segment_size=16):
    """
    Simulate TCP data segmentation and transfer.
    """

    if segment_size <= 0:
        raise ValueError("Segment size must be greater than zero")

    data = message.encode("utf-8")

    segments = [
        data[i:i + segment_size]
        for i in range(0, len(data), segment_size)
    ]

    received_data = b""
    logs = []

    for i, segment in enumerate(segments):

        logs.append(f"TCP: Sending segment {i + 1}")

        received_data += segment

        logs.append(f"Server: Received segment {i + 1}")

        logs.append(f"Server: ACK {i + 1} sent")

    reconstructed_message = received_data.decode("utf-8")

    return {
        "segments": segments,
        "received_message": reconstructed_message,
        "logs": logs
    }


def tcp_connection_termination():
    """
    Simplified TCP connection termination.
    """

    logs = [
        "Client: Sending FIN",
        "Server: FIN received",
        "Server: Sending ACK",
        "Client: ACK received",
        "Server: Sending FIN",
        "Client: Sending final ACK",
        "TCP Connection Closed"
    ]

    return {
        "status": "CLOSED",
        "logs": logs
    }
