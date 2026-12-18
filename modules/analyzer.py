
def calculate_performance(
    total_packets,
    delivered_packets,
    transmissions,
    retransmissions,
    total_data_bytes=0,
    simulation_time=1.0
):
    if total_packets < 0:
        raise ValueError("Total packets cannot be negative")

    if delivered_packets < 0 or delivered_packets > total_packets:
        raise ValueError("Invalid delivered packet count")

    if transmissions < 0 or retransmissions < 0:
        raise ValueError("Transmission counts cannot be negative")

    if simulation_time <= 0:
        raise ValueError("Simulation time must be greater than zero")

    if total_data_bytes < 0:
        raise ValueError("Data size cannot be negative")

    if retransmissions > transmissions:
        raise ValueError("Retransmissions cannot exceed transmissions")

    lost_packets = total_packets - delivered_packets

    delivery_ratio = (
        delivered_packets / total_packets * 100
        if total_packets > 0 else 0
    )

    packet_loss_rate = (
        lost_packets / total_packets * 100
        if total_packets > 0 else 0
    )

    retransmission_rate = (
        retransmissions / transmissions * 100
        if transmissions > 0 else 0
    )

    throughput = total_data_bytes / simulation_time

    efficiency = (
        delivered_packets / transmissions * 100
        if transmissions > 0 else 0
    )

    return {
        "total_packets": total_packets,
        "delivered_packets": delivered_packets,
        "lost_packets": lost_packets,
        "delivery_ratio": round(delivery_ratio, 2),
        "packet_loss_rate": round(packet_loss_rate, 2),
        "transmissions": transmissions,
        "retransmissions": retransmissions,
        "retransmission_rate": round(retransmission_rate, 2),
        "throughput_bytes_per_second": round(throughput, 2),
        "transmission_efficiency": round(efficiency, 2)
    }
