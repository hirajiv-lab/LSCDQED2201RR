from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="dynamiqed",
    version="0.1.0",
    author="Quantum Compilation Research Group",
    author_email="research@quantum-lab.org",
    description="Dynamic Quantum Error Detection Compiler for Surface Codes",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/hirajiv-lab/LSCDQED2201RR",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Quantum Computing",
        "Topic :: Scientific/Engineering :: Physics",
        "Topic :: Software Development :: Compilers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
        "Environment :: GPU :: NVIDIA CUDA",
        "Environment :: Console",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=23.0.0",
            "mypy>=1.0.0",
            "pylint>=3.0.0",
        ],
        "quantum": [
            "qiskit>=1.0.0",
            "cirq>=1.0.0",
            "pytket>=1.0.0",
        ],
        "docs": [
            "sphinx>=7.0.0",
            "sphinx-rtd-theme>=1.0.0",
            "nbsphinx>=0.9.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "dynamiqed-compile=dynamiqed.cli:main",
            "dynamiqed-benchmark=dynamiqed.benchmark:main",
        ],
    },
    include_package_data=True,
    keywords="quantum computing, error correction, surface codes, lattice surgery, compiler, optimization",
    project_urls={
        "Bug Reports": "https://github.com/hirajiv-lab/LSCDQED2201RR/issues",
        "Source": "https://github.com/hirajiv-lab/LSCDQED2201RR",
        "Documentation": "https://github.com/hirajiv-lab/LSCDQED2201RR/wiki",
    },
)
