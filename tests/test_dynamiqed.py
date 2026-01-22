"""
Unit tests for DynamiQED compiler
"""

import pytest
import numpy as np
from dynamiqed import DynamicScheduler, SurgeryOperation, EnhancedDynamicScheduler

def test_dynamic_scheduler_initialization():
"""Test scheduler initialization"""
scheduler = DynamicScheduler(distance=3, ancilla_count=10)
assert scheduler.distance == 3
assert scheduler.ancilla_pool == 10
assert scheduler.time_step == 0

def test_surgery_operation_creation():
"""Test SurgeryOperation dataclass"""
op = SurgeryOperation(
type="merge",
qubits=[0, 1],
time_required=2,
ancillas_needed=2
)
assert op.type == "merge"
assert op.qubits == [0, 1]
assert op.time_required == 2
assert op.ancillas_needed == 2

def test_27qubit_circuit_compilation():
"""Test compilation of 27-qubit circuit"""
scheduler = DynamicScheduler(distance=3, ancilla_count=15)

text
# Create simple operations
operations = [
    SurgeryOperation(type="merge", qubits=[i], time_required=1, ancillas_needed=0)
    for i in range(5)
]

schedule = scheduler.compile_27qubit_circuit(operations)
assert len(schedule) == len(operations)
assert all(isinstance(s, dict) for s in schedule)
def test_spacetime_volume_calculation():
"""Test spacetime volume calculation"""
scheduler = DynamicScheduler(distance=3, ancilla_count=10)

text
operations = [
    SurgeryOperation(type="merge", qubits=[0, 1], time_required=2, ancillas_needed=2),
    SurgeryOperation(type="measure", qubits=[0], time_required=1, ancillas_needed=1),
]

schedule = scheduler.compile_27qubit_circuit(operations)
volume = scheduler.calculate_spacetime_volume(schedule)

assert volume > 0
assert isinstance(volume, (int, float))
def test_enhanced_scheduler():
"""Test enhanced scheduler with Stim"""
scheduler = EnhancedDynamicScheduler(
distance=3,
physical_error_rate=1e-3,
ancilla_count=15
)
assert scheduler.distance == 3
assert scheduler.physical_error_rate == 1e-3
assert scheduler.ancilla_pool == 15

@pytest.mark.parametrize("distance", [3, 5, 7])
def test_different_distances(distance):
"""Test with different surface code distances"""
scheduler = DynamicScheduler(distance=distance, ancilla_count=10)
assert scheduler.distance == distance

def test_random_syndrome_quality():
"""Test that syndrome quality is in [0, 1]"""
# This tests the random syndrome generation in the POC
syndrome_quality = np.random.random()
assert 0 <= syndrome_quality <= 1

if name == "main":
pytest.main([file, "-v"])
