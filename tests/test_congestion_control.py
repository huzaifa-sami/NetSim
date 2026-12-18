
from modules.congestion_control import simulate_congestion_control

result = simulate_congestion_control(
    total_rounds=10,
    initial_cwnd=1,
    ssthresh=8
)

print("\n===== TCP CONGESTION CONTROL =====")

for item in result["results"]:
    print(
        f"Round {item['round']} | "
        f"Phase: {item['phase']} | "
        f"cwnd: {item['cwnd']}"
    )

print("\n===== VERIFICATION =====")
print("Total Rounds:", len(result["results"]))
print("Simulation Successful:", len(result["results"]) == 10)
