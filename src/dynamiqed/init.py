"""
DynamiQED: Dynamic Quantum Error Detection Compiler
Adaptive lattice surgery compilation with dynamical quantum error detection.
"""

version = "0.1.0"
author = "Quantum Compilation Research Group"
email = "research@quantum-lab.org"

from .dynamiqed_poc import DynamicScheduler, SurgeryOperation, LogicalQubit
from .dynamiqed_stim import EnhancedDynamicScheduler, SurfaceCodePatch
from .surface_code_real import RealisticDynamicScheduler, SurfaceCodeLattice

all = [
"DynamicScheduler",
"EnhancedDynamicScheduler",
"RealisticDynamicScheduler",
"SurgeryOperation",
"LogicalQubit",
"SurfaceCodePatch",
"SurfaceCodeLattice",
]
