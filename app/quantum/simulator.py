"""Quantum simulation lab - classical simulation of quantum systems.
Educational only. Does not access real quantum hardware.
"""
import numpy as np
from typing import List


class Qubit:
    def __init__(self):
        # |0>
        self.state = np.array([1.0 + 0j, 0.0 + 0j])

    def measure(self) -> int:
        probs = np.abs(self.state) ** 2
        return int(np.random.choice([0, 1], p=probs))


class QuantumCircuit:
    def __init__(self, n_qubits: int = 1):
        self.n = n_qubits
        self.state = np.zeros(2 ** n_qubits, dtype=complex)
        self.state[0] = 1.0

    def h(self, qubit: int):
        # Hadamard on qubit (simplified single-qubit for demo)
        if self.n == 1:
            h = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
            self.state = h @ self.state

    def x(self, qubit: int):
        if self.n == 1:
            x = np.array([[0, 1], [1, 0]])
            self.state = x @ self.state

    def probabilities(self) -> List[float]:
        return list(np.abs(self.state) ** 2)

    def measure_all(self) -> int:
        probs = self.probabilities()
        return int(np.random.choice(range(len(probs)), p=probs))


def demo():
    qc = QuantumCircuit(1)
    qc.h(0)
    print("After H:", qc.probabilities())
    return qc.measure_all()
