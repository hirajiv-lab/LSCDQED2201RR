import numpy as np
import stim
from typing import List, Dict
from dataclasses import dataclass
import matplotlib.pyplot as plt

@dataclass
class SurfaceCodeLattice:
    """Real surface code lattice with distance d"""
    distance: int
    physical_error_rate: float
    rounds: int = 1
    
    def __post_init__(self):
        # Create a real surface code circuit using stim's surface_code functionality
        self.circuit = stim.Circuit.generated(
            "surface_code:rotated_memory_x",
            rounds=self.rounds,
            distance=self.distance,
            after_clifford_depolarization=self.physical_error_rate,
            before_round_data_depolarization=self.physical_error_rate,
        )
    
    def measure_syndromes(self, shots=100):
        """Measure syndromes and return error statistics"""
        sampler = self.circuit.compile_detector_sampler()
        samples = sampler.sample(shots=shots, separate_observables=True)
        
        # Analyze syndrome measurements
        detector_samples = samples[0]
        observable_samples = samples[1]
        
        # Calculate logical error rate
        logical_errors = np.any(observable_samples, axis=1)
        logical_error_rate = np.mean(logical_errors)
        
        # Calculate average syndrome weight
        syndrome_weights = np.sum(detector_samples, axis=1)
        avg_syndrome_weight = np.mean(syndrome_weights)
        max_syndrome_weight = np.max(syndrome_weights)
        
        return {
            'logical_error_rate': logical_error_rate,
            'avg_syndrome_weight': avg_syndrome_weight,
            'max_syndrome_weight': max_syndrome_weight,
            'detector_samples': detector_samples,
            'observable_samples': observable_samples
        }

class RealisticDynamicScheduler:
    def __init__(self, distance=3, physical_error_rate=1e-3, ancilla_count=10):
        self.distance = distance
        self.physical_error_rate = physical_error_rate
        self.ancilla_pool = ancilla_count
        self.time_step = 0
        self.syndrome_history = []
        
        # Create surface code lattice for syndrome simulation
        self.lattice = SurfaceCodeLattice(
            distance=distance,
            physical_error_rate=physical_error_rate,
            rounds=1
        )
    
    def adaptive_threshold(self, syndrome_data):
        """Calculate adaptive threshold based on syndrome history"""
        if not self.syndrome_history:
            return 0.8  # Default threshold
        
        # Use exponential moving average of syndrome weights
        recent_weights = self.syndrome_history[-10:] if len(self.syndrome_history) >= 10 else self.syndrome_history
        avg_weight = np.mean(recent_weights)
        
        # Higher weight -> lower threshold (more conservative)
        threshold = 0.9 - min(0.3, avg_weight / 100)
        return max(0.5, threshold)  # Keep threshold between 0.5 and 0.9
    
    def schedule_operation(self, op, current_syndrome_weight):
        """Decide whether to insert error detection"""
        threshold = self.adaptive_threshold(self.syndrome_history)
        
        # Normalize syndrome weight to [0, 1] range
        max_possible_weight = self.distance * self.distance  # Rough estimate
        normalized_weight = min(1.0, current_syndrome_weight / max_possible_weight)
        syndrome_quality = 1.0 - normalized_weight
        
        if syndrome_quality > threshold:
            return False, syndrome_quality  # No detection needed
        else:
            return True, syndrome_quality  # Detection needed
    
    def simulate_27qubit_circuit(self):
        """Simulate a 27-qubit circuit with realistic surface code"""
        results = []
        
        # Simulate 27 logical qubits
        for qubit_id in range(27):
            # Measure syndromes for this qubit
            syndrome_data = self.lattice.measure_syndromes(shots=10)
            current_weight = syndrome_data['avg_syndrome_weight']
            self.syndrome_history.append(current_weight)
            
            # Simulate different types of operations
            op_types = ['initialize', 'merge', 'split', 'measure']
            for op_type in op_types:
                needs_detection, quality = self.schedule_operation(op_type, current_weight)
                
                results.append({
                    'qubit': qubit_id,
                    'operation': op_type,
                    'needs_detection': needs_detection,
                    'syndrome_quality': quality,
                    'syndrome_weight': current_weight,
                    'logical_error_rate': syndrome_data['logical_error_rate']
                })
                
                if needs_detection:
                    self.time_step += 3 * self.distance  # Add detection cycles
        
        return results

def analyze_threshold_scaling():
    """Analyze how the threshold scales with distance and error rate"""
    distances = [3, 5, 7]
    error_rates = [1e-4, 5e-4, 1e-3, 5e-3]
    
    results = []
    
    for d in distances:
        for p in error_rates:
            scheduler = RealisticDynamicScheduler(
                distance=d,
                physical_error_rate=p,
                ancilla_count=15
            )
            
            # Run simulation
            circuit_results = scheduler.simulate_27qubit_circuit()
            
            # Calculate statistics
            detections = sum(1 for r in circuit_results if r['needs_detection'])
            total_ops = len(circuit_results)
            detection_rate = detections / total_ops
            
            avg_quality = np.mean([r['syndrome_quality'] for r in circuit_results])
            avg_error = np.mean([r['logical_error_rate'] for r in circuit_results])
            
            results.append({
                'distance': d,
                'error_rate': p,
                'detection_rate': detection_rate,
                'avg_quality': avg_quality,
                'avg_logical_error': avg_error,
                'total_time': scheduler.time_step
            })
    
    return results

def plot_threshold_analysis(results):
    """Create publication-quality plots"""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Group by distance
    distances = sorted(set(r['distance'] for r in results))
    colors = ['blue', 'green', 'red', 'purple']
    
    # Plot 1: Detection rate vs error rate for different distances
    ax = axes[0, 0]
    for i, d in enumerate(distances):
        d_results = [r for r in results if r['distance'] == d]
        error_rates = [r['error_rate'] for r in d_results]
        detection_rates = [r['detection_rate'] for r in d_results]
        
        ax.loglog(error_rates, detection_rates, 'o-', color=colors[i], 
                  label=f'd={d}', linewidth=2, markersize=8)
    
    ax.set_xlabel('Physical Error Rate', fontsize=12)
    ax.set_ylabel('Detection Rate', fontsize=12)
    ax.set_title('Detection Rate vs Error Rate', fontsize=14, fontweight='bold')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    # Plot 2: Logical error rate vs physical error rate
    ax = axes[0, 1]
    for i, d in enumerate(distances):
        d_results = [r for r in results if r['distance'] == d]
        error_rates = [r['error_rate'] for r in d_results]
        logical_errors = [r['avg_logical_error'] for r in d_results]
        
        ax.loglog(error_rates, logical_errors, 's--', color=colors[i], 
                  label=f'd={d}', linewidth=2, markersize=8)
    
    ax.set_xlabel('Physical Error Rate', fontsize=12)
    ax.set_ylabel('Logical Error Rate', fontsize=12)
    ax.set_title('Error Suppression', fontsize=14, fontweight='bold')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    # Plot 3: Total time vs error rate
    ax = axes[1, 0]
    for i, d in enumerate(distances):
        d_results = [r for r in results if r['distance'] == d]
        error_rates = [r['error_rate'] for r in d_results]
        total_times = [r['total_time'] for r in d_results]
        
        ax.semilogx(error_rates, total_times, '^-', color=colors[i], 
                    label=f'd={d}', linewidth=2, markersize=8)
    
    ax.set_xlabel('Physical Error Rate', fontsize=12)
    ax.set_ylabel('Total Time (cycles)', fontsize=12)
    ax.set_title('Time Overhead', fontsize=14, fontweight='bold')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    # Plot 4: Syndrome quality histogram
    ax = axes[1, 1]
    all_qualities = []
    for r in results:
        # Get some sample data
        scheduler = RealisticDynamicScheduler(
            distance=r['distance'],
            physical_error_rate=r['error_rate']
        )
        sample_results = scheduler.simulate_27qubit_circuit()
        qualities = [res['syndrome_quality'] for res in sample_results[:50]]
        all_qualities.extend(qualities)
    
    ax.hist(all_qualities, bins=20, alpha=0.7, color='steelblue', edgecolor='black')
    ax.set_xlabel('Syndrome Quality', fontsize=12)
    ax.set_ylabel('Frequency', fontsize=12)
    ax.set_title('Syndrome Quality Distribution', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('threshold_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()

if __name__ == "__main__":
    print("Realistic Surface Code Simulation with Adaptive Threshold")
    print("=" * 60)
    
    # Run threshold analysis
    results = analyze_threshold_scaling()
    
    print("\nResults Summary:")
    print("-" * 60)
    print(f"{'Distance':<10} {'Error Rate':<12} {'Detect Rate':<12} {'Logical Error':<15} {'Total Time':<12}")
    print("-" * 60)
    
    for r in results:
        print(f"{r['distance']:<10} {r['error_rate']:<12.2e} {r['detection_rate']:<12.3f} "
              f"{r['avg_logical_error']:<15.3e} {r['total_time']:<12}")
    
    # Create plots
    try:
        plot_threshold_analysis(results)
        print("\nPlots saved as 'threshold_analysis.png'")
    except Exception as e:
        print(f"\nCould not create plots: {e}")
    
    # Calculate average savings
    detection_rates = [r['detection_rate'] for r in results]
    avg_detection_rate = np.mean(detection_rates)
    static_detection_rate = 0.33  # Static: detect every 3 ops
    
    savings = (static_detection_rate - avg_detection_rate) / static_detection_rate * 100
    print(f"\nAverage detection rate: {avg_detection_rate:.3f}")
    print(f"Static detection rate: {static_detection_rate:.3f}")
    print(f"Potential spacetime savings: {savings:.1f}%")
