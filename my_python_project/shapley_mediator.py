#!/usr/bin/env python3
from typing import List, Tuple, Dict, Optional
import random

def shapley_probs_for_user(sigmas: List[float]) -> Tuple[List[float], float]:
    N = len(sigmas)
    sorted_vals = sorted(sigmas)
    deltas = [sorted_vals[0] - 0.0] + [sorted_vals[k] - sorted_vals[k-1] for k in range(1, N)]
    def last_index_of(v: float) -> int:
        idx = -1
        for k, val in enumerate(sorted_vals):
            if abs(val - v) < 1e-12:
                idx = k
        return idx

    probs = []
    for v in sigmas:
        rho = last_index_of(v)
        p = sum(deltas[k] / (N - k) for k in range(rho + 1))
        probs.append(p)
    p_none = 1.0 - max(sigmas) if sigmas else 1.0
    # Clip numerically
    probs = [max(0.0, min(1.0, p)) for p in probs]
    p_none = max(0.0, min(1.0, p_none))
    return probs, p_none

def shapley_probs_for_all_users(satisfaction_matrix: List[List[float]]) -> Dict[int, Dict[str, List[float]]]:
    results = {}
    for i, row in enumerate(satisfaction_matrix):
        probs, p_none = shapley_probs_for_user(row)
        results[i] = {"provider_probs": probs, "p_none": p_none}
    return results

def provider_expected_payoffs(satisfaction_matrix: List[List[float]]) -> List[float]:
    if not satisfaction_matrix:
        return []
    N = len(satisfaction_matrix[0])
    payoffs = [0.0] * N
    for row in satisfaction_matrix:
        probs, _ = shapley_probs_for_user(row)
        for j in range(N):
            payoffs[j] += probs[j]
    return payoffs

def sample_display_for_user(sigmas: List[float], rng: Optional[random.Random]=None) -> Optional[int]:
    r = rng or random
    y = r.random()
    top = max(sigmas) if sigmas else 0.0
    if y > top:
        return None
    candidates = [j for j, s in enumerate(sigmas) if s >= y]
    return r.choice(candidates) if candidates else None

if __name__ == "__main__":
    # Example usage
    example_matrix = [
        [0.8, 0.9],
        [0.7, 0.8],
        [0.9, 0.1],
    ]
    results = shapley_probs_for_all_users(example_matrix)
    payoffs = provider_expected_payoffs(example_matrix)
    print("Per-user probabilities (provider_probs, p_none):")
    for i, res in results.items():
        print(f"User {i}: {res['provider_probs']} | p_none={res['p_none']:.2f}")
    print("Provider expected payoffs:", payoffs)
