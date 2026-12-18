
def simulate_congestion_control(
    total_rounds=10,
    initial_cwnd=1,
    ssthresh=8
):
    if total_rounds < 1:
        raise ValueError("Total rounds must be at least 1")
    if initial_cwnd < 1 or ssthresh < 1:
        raise ValueError("cwnd and ssthresh must be positive")

    cwnd = initial_cwnd
    logs = []
    results = []

    for round_number in range(1, total_rounds + 1):
        if cwnd < ssthresh:
            phase = "Slow Start"
            cwnd = cwnd * 2
        else:
            phase = "Congestion Avoidance"
            cwnd = cwnd + 1

        results.append({
            "round": round_number,
            "phase": phase,
            "cwnd": cwnd
        })

        logs.append(
            f"Round {round_number}: {phase}, cwnd = {cwnd}"
        )

    return {
        "results": results,
        "logs": logs
    }
