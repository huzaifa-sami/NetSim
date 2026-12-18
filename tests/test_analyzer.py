
from modules.analyzer import calculate_performance

result = calculate_performance(
    total_packets=8,
    delivered_packets=8,
    transmissions=9,
    retransmissions=1,
    total_data_bytes=800,
    simulation_time=2
)

print("\n===== NETSIM PERFORMANCE ANALYZER =====")

for metric, value in result.items():
    print(f"{metric}: {value}")

print("\n===== VERIFICATION =====")

print("Delivery Ratio Correct:",
      result["delivery_ratio"] == 100)

print("Retransmission Rate Correct:",
      result["retransmission_rate"] == 11.11)

print("Throughput Correct:",
      result["throughput_bytes_per_second"] == 400)

print("Efficiency Correct:",
      result["transmission_efficiency"] == 88.89)
