
import random


def simulate_go_back_n(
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

    logs = []
    delivered = []
    transmissions = 0
    retransmissions = 0
    attempts = [0] * len(messages)

    base = 0
    receiver_expected = 0
    total_packets = len(messages)

    while base < total_packets:
        window_end = min(base + window_size, total_packets)
        old_base = base

        logs.append(
            f"\nSender: Sending window packets {base} to {window_end - 1}"
        )

        for seq in range(base, window_end):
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

            if seq == receiver_expected:
                delivered.append(messages[seq])
                logs.append(
                    f"Receiver: Packet {seq} accepted: {messages[seq]}"
                )

                receiver_expected += 1
                base = receiver_expected

                logs.append(
                    f"Receiver: Cumulative ACK {receiver_expected - 1}"
                )
            else:
                logs.append(
                    f"Receiver: Out-of-order packet {seq} discarded"
                )

        if base < window_end:
            logs.append("Sender: Timeout! Go-Back-N retransmission")
        elif base > old_base:
            logs.append("Sender: Window advanced")

    return {
        "delivered_messages": delivered,
        "total_packets": total_packets,
        "transmissions": transmissions,
        "retransmissions": retransmissions,
        "logs": logs
    }
