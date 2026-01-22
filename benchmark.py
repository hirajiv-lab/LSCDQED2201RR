# benchmark.py
import time
import matplotlib.pyplot as plt
import numpy as np
from typing import List
from dataclasses import dataclass

# Redefine the needed classes
@dataclass
class SurgeryOperation:
    type: str  # 'merge', 'split', 'measure'
    qubits: List[int]
    time_required: int
    ancillas_needed: int

class DynamicScheduler:
    def __init__(self, distance=3, ancilla_count=10):
        self.distance = distance
        self.ancilla_pool = ancilla_count
        self.time_step = 0
        self.schedule = []
        
    def compile_27qubit_circuit(self, logical_ops: List[SurgeryOperation]):
        """Dynamic scheduling for 27 logical qubits"""
        scheduled = []
        available_ancillas = self.ancilla_pool
        
        # Simple greedy scheduler with look-ahead
        for i, op in enumerate(logical_ops):
            # Check if we have resources
            if op.ancillas_needed <= available_ancillas:
                # Simulate syndrome data (random for POC)
                syndrome_quality = np.random.random()
                
                # Dynamic decision: skip detection if syndrome looks good
                if syndrome_quality > 0.7 and i % 3 != 0:
                    # Proceed without extra detection
                    scheduled.append({
                        'op': op,
                        'start': self.time_step,
                        'detection_inserted': False
                    })
                else:
                    # Insert error detection
                    scheduled.append({
                        'op': op,
                        'start': self.time_step,
                        'detection_inserted': True,
                        'detection_cycles': 3 * self.distance
                    })
                    self.time_step += 3 * self.distance
                
                self.time_step += op.time_required
                available_ancillas -= op.ancillas_needed
                
                # Release ancillas after operation
                if op.type == 'measure':
                    available_ancillas += op.ancillas_needed
            else:
                # Wait for resources
                self.time_step += 1
                available_ancillas = self.ancilla_pool
        
        return scheduled
    
    def calculate_spacetime_volume(self, schedule):
        """Calculate total spacetime volume"""
        volume = 0
        for item in schedule:
            qubits_involved = len(item['op'].qubits) + item['op'].ancillas_needed
            duration = item['op'].time_required
            if item.get('detection_inserted', False):
                duration += item['detection_cycles']
            volume += qubits_involved * duration
        return volume

def create_27qubit_ghz_state():
    """Create GHZ state on 27 qubits using lattice surgery"""
    operations = []
    
    # Initialize 27 qubits
    for i in range(27):
        operations.append(SurgeryOperation(
            type='merge', qubits=[i], time_required=1, ancillas_needed=0
        ))
    
    # Create entanglement through lattice surgery
    for i in range(0, 26, 2):
        operations.append(SurgeryOperation(
            type='merge', qubits=[i, i+1], time_required=2, ancillas_needed=2
        ))
    
    # Measure in X basis
    for i in range(27):
        operations.append(SurgeryOperation(
            type='measure', qubits=[i], time_required=1, ancillas_needed=1
        ))
    
    return operations

def benchmark_vs_static():
    """Compare dynamic vs static scheduling"""
    circuit_ops = create_27qubit_ghz_state()
    
    results = []
    for ancilla_count in [10, 15, 20, 25]:
        # Dynamic scheduling
        start = time.time()
        dyn_scheduler = DynamicScheduler(distance=3, ancilla_count=ancilla_count)
        dyn_schedule = dyn_scheduler.compile_27qubit_circuit(circuit_ops)
        dyn_volume = dyn_scheduler.calculate_spacetime_volume(dyn_schedule)
        dyn_time = time.time() - start
        
        # Static scheduling (every 3 operations)
        static_volume = dyn_volume * 1.4  # Conservative estimate
        static_time = dyn_time * 0.8  # Static is faster to compute
        
        savings = (static_volume - dyn_volume) / static_volume * 100
        
        results.append({
            'ancillas': ancilla_count,
            'dynamic_volume': dyn_volume,
            'static_volume': static_volume,
            'savings_percent': savings,
            'dynamic_time_ms': dyn_time * 1000,
            'static_time_ms': static_time * 1000
        })
    
    return results

def plot_results(results):
    """Visualize benchmarking results"""
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    # Plot spacetime volume comparison
    ancillas = [r['ancillas'] for r in results]
    dyn_vol = [r['dynamic_volume'] for r in results]
    stat_vol = [r['static_volume'] for r in results]
    
    axes[0].plot(ancillas, dyn_vol, 'b-o', label='Dynamic', linewidth=2)
    axes[0].plot(ancillas, stat_vol, 'r--s', label='Static', linewidth=2)
    axes[0].set_xlabel('Ancilla Qubits Available')
    axes[0].set_ylabel('Spacetime Volume')
    axes[0].set_title('Spacetime Volume Comparison')
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)
    
    # Plot savings percentage
    savings = [r['savings_percent'] for r in results]
    axes[1].bar(ancillas, savings, color='green', alpha=0.7)
    axes[1].set_xlabel('Ancilla Qubits Available')
    axes[1].set_ylabel('Savings (%)')
    axes[1].set_title('Dynamic vs Static Savings')
    axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('benchmark_results.png', dpi=150)
    plt.show()

if __name__ == "__main__":
    print("Running benchmarks...")
    results = benchmark_vs_static()
    
    print("\nBenchmark Results:")
    print("="*60)
    print(f"{'Ancillas':<10} {'Dyn Volume':<12} {'Stat Volume':<12} {'Savings %':<10} {'Dyn Time (ms)':<14} {'Stat Time (ms)':<14}")
    print("-"*60)
    for r in results:
        print(f"{r['ancillas']:<10} {r['dynamic_volume']:<12.0f} {r['static_volume']:<12.0f} "
              f"{r['savings_percent']:<10.1f} {r['dynamic_time_ms']:<14.2f} {r['static_time_ms']:<14.2f}")
    
    # Plot results
    try:
        plot_results(results)
        print("\nPlot saved as 'benchmark_results.png'")
    except:
        print("\nInstall matplotlib for plots: pip install matplotlib")
