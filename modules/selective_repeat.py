
import random


def simulate_selective_repeat(
    messages,
    window_size=4,
    packet_loss=20,
    corruption=0,
    channel_plan=None
):
    if window_size < 1:
        raise ValueError("Window size must be at least 1")

    if not 0 <= packet_loss <= 100:
        raise ValueError("Packet loss must be between 0 and 100")

    if not 0 <= corruption <= 100:
        raise ValueError("Corruption must be between 0 and 100")

    total = len(messages)
    acknowledged = set()
    receiver_buffer = {}
    delivered = []
    attempts = [0] * total

    transmissions = 0
    retransmissions = 0
    logs = []
    base = 0

    while base < total:
        window_end = min(base + window_size, total)

        logs.append(
            f"\nSender: Window {base} to {window_end - 1}"
        )

        for seq in range(base, window_end):
            if seq in acknowledged:
                continue

            transmissions += 1

            if attempts[seq] > 0:
                retransmissions += 1

            attempts[seq] += 1
            logs.append(f"Sender: Sending packet {seq}")

            if channel_plan is not None:
                event = channel_plan[seq][attempts[seq] - 1]
                packet_lost = event["lost"]
                packet_corrupted = event["corrupted"]
            else:
                packet_lost = random.random() < packet_loss / 100
                packet_corrupted = random.random() < corruption / 100

            if packet_lost:
                logs.append(f"Channel: Packet {seq} lost")
                continue

            if packet_corrupted:
                logs.append(f"Receiver: Packet {seq} corrupted")
                continue

            if seq not in receiver_buffer:
                receiver_buffer[seq] = messages[seq]
                logs.append(
                    f"Receiver: Packet {seq} accepted and buffered"
                )

            acknowledged.add(seq)
            logs.append(f"Receiver: Sending ACK {seq}")

        while base in receiver_buffer:
            delivered.append(receiver_buffer[base])
            logs.append(f"Receiver: Delivering packet {base}")
            base += 1

        if base < total:
            logs.append(
                "Sender: Missing packets will be retransmitted"
            )

    return {
        "delivered_messages": delivered,
        "total_packets": total,
        "transmissions": transmissions,
        "retransmissions": retransmissions,
        "logs": logs
    }
