
def simulate_flow_control(
    messages,
    receiver_capacity=3
):
    """
    Simulate receiver-based sliding window flow control.
    """

    if receiver_capacity < 1:
        raise ValueError("Receiver capacity must be at least 1")

    logs = []
    delivered = []

    sender_position = 0
    total = len(messages)

    while sender_position < total:

        # Receiver advertises available window
        window_end = min(
            sender_position + receiver_capacity,
            total
        )

        logs.append(
            f"Receiver: Advertised window = {receiver_capacity}"
        )

        # Sender transmits within receiver window
        while sender_position < window_end:

            message = messages[sender_position]

            logs.append(
                f"Sender: Sending packet {sender_position}"
            )

            delivered.append(message)

            logs.append(
                f"Receiver: Packet {sender_position} received"
            )

            sender_position += 1

        logs.append("Receiver: Acknowledgement sent")
        logs.append("Sender: Window updated")

    return {
        "delivered_messages": delivered,
        "total_packets": total,
        "logs": logs
    }
