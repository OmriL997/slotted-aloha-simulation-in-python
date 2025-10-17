import numpy as np
import matplotlib.pyplot as plt
import random

def generate_packet_arrivals(lambda_rate, num_slots):
    """Generate packet arrival times for a single station using Poisson process"""
    arrivals = []
    current_time = 0

    while current_time < num_slots:
        # Generate inter-arrival time using the given formula
        x = random.random()  # Random value between 0 and 1
        interval = -(1/lambda_rate) * np.log(x) + 1
        current_time += interval

        if current_time < num_slots:
            arrivals.append(int(current_time))  # Convert to slot number

    return arrivals

def simulate_slotted_aloha(lambda_rate, num_stations, num_slots):
    """Simulate slotted ALOHA protocol"""

    # Generate packet arrivals for each station
    all_arrivals = []
    for station in range(num_stations):
        station_arrivals = generate_packet_arrivals(lambda_rate, num_slots)
        # Add station ID to each arrival
        for arrival_time in station_arrivals:
            all_arrivals.append((arrival_time, station))

    # Sort arrivals by time
    all_arrivals.sort()

    # Initialize counters
    successful_transmissions = 0
    collisions = 0
    total_packets = len(all_arrivals)

    # Create a dictionary to track packets in each slot
    slot_packets = {}
    for arrival_time, station in all_arrivals:
        if arrival_time not in slot_packets:
            slot_packets[arrival_time] = []
        slot_packets[arrival_time].append(station)

    # Analyze each slot
    for slot_time in range(num_slots):
        if slot_time in slot_packets:
            packets_in_slot = len(slot_packets[slot_time])

            if packets_in_slot == 1:
                # Successful transmission
                successful_transmissions += 1
            elif packets_in_slot > 1:
                # Collision
                collisions += packets_in_slot

    # Calculate metrics
    throughput = successful_transmissions / num_slots
    packet_loss_rate = collisions / total_packets if total_packets > 0 else 0

    return {
        'throughput': throughput,
        'successful_transmissions': successful_transmissions,
        'collisions': collisions,
        'total_packets': total_packets,
        'packet_loss_rate': packet_loss_rate,
        'offered_load': total_packets / num_slots
    }

def run_simulation_suite():
    """Run simulations for different lambda values"""

    # Simulation parameters
    num_stations = 200
    num_slots = 100000
    lambda_min = 0.0005
    lambda_max = 0.03
    lambda_step = 0.0005

    # Generate lambda values
    lambda_values = np.arange(lambda_min, lambda_max + lambda_step, lambda_step)

    # Storage for results
    results = {
        'lambda': [],
        'throughput': [],
        'offered_load': [],
        'packet_loss_rate': []
    }

    print(f"Running slotted ALOHA simulation with {num_stations} stations")
    print(f"Number of slots per simulation: {num_slots}")
    print(f"Lambda range: {lambda_min} to {lambda_max} (step: {lambda_step})")
    print("-" * 60)

    for i, lam in enumerate(lambda_values):
        print(f"Progress: {i+1}/{len(lambda_values)} - Lambda = {lam:.4f}")

        # Run simulation
        result = simulate_slotted_aloha(lam, num_stations, num_slots)

        # Store results
        results['lambda'].append(lam)
        results['throughput'].append(result['throughput'])
        results['offered_load'].append(result['offered_load'])
        results['packet_loss_rate'].append(result['packet_loss_rate'])

        # Print progress info
        if (i + 1) % 10 == 0 or i == len(lambda_values) - 1:
            print(f"  Throughput: {result['throughput']:.4f}")
            print(f"  Offered Load: {result['offered_load']:.4f}")
            print(f"  Loss Rate: {result['packet_loss_rate']:.4f}")

    return results

def plot_results(results):
    """Plot simulation results"""

    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(12, 10))

    # Throughput vs Lambda
    ax1.plot(results['lambda'], results['throughput'], 'b-', linewidth=2)
    ax1.set_xlabel('Lambda (λ)')
    ax1.set_ylabel('Throughput (packets/slot)')
    ax1.set_title('Throughput vs Data Birth Rate')
    ax1.grid(True, alpha=0.3)

    # Throughput vs Offered Load
    ax2.plot(results['offered_load'], results['throughput'], 'r-', linewidth=2)
    ax2.set_xlabel('Offered Load (packets/slot)')
    ax2.set_ylabel('Throughput (packets/slot)')
    ax2.set_title('Throughput vs Offered Load')
    ax2.grid(True, alpha=0.3)

    # Packet Loss Rate vs Lambda
    ax3.plot(results['lambda'], results['packet_loss_rate'], 'g-', linewidth=2)
    ax3.set_xlabel('Lambda (λ)')
    ax3.set_ylabel('Packet Loss Rate')
    ax3.set_title('Packet Loss Rate vs Data Birth Rate')
    ax3.grid(True, alpha=0.3)

    # Offered Load vs Lambda
    ax4.plot(results['lambda'], results['offered_load'], 'm-', linewidth=2)
    ax4.set_xlabel('Lambda (λ)')
    ax4.set_ylabel('Offered Load (packets/slot)')
    ax4.set_title('Offered Load vs Data Birth Rate')
    ax4.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

# Main execution
if __name__ == "__main__":
    # Set random seed for reproducibility
    random.seed(42)
    np.random.seed(42)

    # Run the simulation suite
    results = run_simulation_suite()

    # Plot results
    plot_results(results)

    # Print summary statistics
    print("\n" + "="*60)
    print("SIMULATION SUMMARY")
    print("="*60)
    max_throughput_idx = np.argmax(results['throughput'])
    print(f"Maximum throughput: {results['throughput'][max_throughput_idx]:.4f}")
    print(f"Achieved at lambda: {results['lambda'][max_throughput_idx]:.4f}")
    print(f"Corresponding offered load: {results['offered_load'][max_throughput_idx]:.4f}")

    # Theoretical maximum throughput for slotted ALOHA is 1/e ≈ 0.368
    theoretical_max = 1/np.e
    print(f"Theoretical maximum throughput: {theoretical_max:.4f}")
    print(f"Simulation efficiency: {results['throughput'][max_throughput_idx]/theoretical_max*100:.1f}%")
