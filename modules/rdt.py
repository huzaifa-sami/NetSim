
import random


def simulate_rdt(
    messages,
    version="RDT 3.0",
    packet_loss=0.0,
    corruption=0.0,
    ack_loss=0.0
):
    if version not in ("RDT 1.0", "RDT 2.0", "RDT 3.0"):
        raise ValueError("Unsupported RDT version")

    for probability in (packet_loss, corruption, ack_loss):
        if not 0 <= probability <= 100:
            raise ValueError("Probabilities must be between 0 and 100")

    if version == "RDT 1.0":
        packet_loss = corruption = ack_loss = 0

    elif version == "RDT 2.0":
        packet_loss = ack_loss = 0

    logs = []
    delivered = []
    transmissions = 0
    retransmissions = 0
    sequence_number = 0

    for message in messages:
        acknowledged = False
        receiver_has_packet = False
        attempts = 0

        while not acknowledged:
            attempts += 1

            if attempts > 1000:
                raise RuntimeError("Maximum retransmission attempts reached")

            transmissions += 1

            seq = sequence_number if version == "RDT 3.0" else 0

            logs.append(f"Sender: Sending packet, sequence number {seq}")

            # Packet loss
            if random.random() < packet_loss / 100:
                logs.append("Channel: Packet lost")
                logs.append("Sender: Timeout, retransmitting")
                retransmissions += 1
                continue

            # Corruption
            if random.random() < corruption / 100:
                logs.append("Receiver: Corrupted packet detected")
                logs.append("Receiver: Sending NAK")
                logs.append("Sender: NAK received, retransmitting")
                retransmissions += 1
                continue

            # Receiver handles new packet or duplicate
            if not receiver_has_packet:
                delivered.append(message)
                receiver_has_packet = True
                logs.append(f"Receiver: Data delivered: {message}")
            else:
                logs.append("Receiver: Duplicate packet ignored")

            # ACK loss
            if random.random() < ack_loss / 100:
                logs.append("Channel: ACK lost")
                logs.append("Sender: Timeout, retransmitting")
                retransmissions += 1
                continue

            logs.append(f"Receiver: Sending ACK {seq}")
            logs.append(f"Sender: ACK {seq} received")

            acknowledged = True

        if version == "RDT 3.0":
            sequence_number = 1 - sequence_number

    return {
        "version": version,
        "delivered_messages": delivered,
        "transmissions": transmissions,
        "retransmissions": retransmissions,
        "logs": logs
    }
