from shapley_mediator import (
    shapley_probs_for_user,
    shapley_probs_for_all_users,
    provider_expected_payoffs,
    sample_display_for_user,
)
import matplotlib.pyplot as plt
import numpy as np


# Generate 100 matrices and collect last provider payoffs
last_provider_payoffs = []
matrix_sizes = []
N = 1000
print(f"Generating {N} matrices and calculating payoffs...")
for i in range(N):
    # Vary the number of providers from 2 to 101
    x = i + 1  # x ranges from 1 to 100, giving us 2 to 101 providers
    
    # Create satisfaction matrix: single user, providers with satisfaction from 0 to 1
    satisfaction_values = [float(j)/x for j in range(x+1)]
    satisfaction_matrix = [satisfaction_values]
    
    # Calculate payoffs for this matrix
    payoffs = provider_expected_payoffs(satisfaction_matrix)
    
    # Store the last provider's payoff (highest satisfaction provider)
    if payoffs:
        last_provider_payoffs.append(payoffs[-1])
        matrix_sizes.append(x+1)  # Number of providers
    
    if (i + 1) % 20 == 0:
        print(f"Processed {i + 1}/{N} matrices...")

print(f"Generated {len(last_provider_payoffs)} payoff values")

# Create the graph
plt.figure(figsize=(12, 8))
plt.plot(matrix_sizes, last_provider_payoffs, 'bo-', linewidth=2, markersize=4, alpha=0.7)
plt.xlabel('Number of Providers', fontsize=12)
plt.ylabel('Payoff of Last Provider (Highest Satisfaction)', fontsize=12)
plt.title('Payoff of Highest Satisfaction Provider vs Number of Providers\n(Single User, Linear Satisfaction Distribution)', fontsize=14)
plt.grid(True, alpha=0.3)
plt.tight_layout()

# Add some statistics
mean_payoff = np.mean(last_provider_payoffs)
plt.axhline(y=mean_payoff, color='r', linestyle='--', alpha=0.7, 
           label=f'Mean Payoff: {mean_payoff:.3f}')
plt.legend()

plt.show()

# Print some statistics
print(f"\nStatistics for Last Provider Payoffs:")
print(f"Mean: {np.mean(last_provider_payoffs):.4f}")
print(f"Std Dev: {np.std(last_provider_payoffs):.4f}")
print(f"Min: {np.min(last_provider_payoffs):.4f} (at {matrix_sizes[np.argmin(last_provider_payoffs)]} providers)")
print(f"Max: {np.max(last_provider_payoffs):.4f} (at {matrix_sizes[np.argmax(last_provider_payoffs)]} providers)")

# Show detailed example for the first few matrices
print(f"\nDetailed Examples:")
print("=" * 50)
for i in range(min(10, len(matrix_sizes))):
    x = i + 1
    satisfaction_values = [float(j)/x for j in range(x+1)]
    satisfaction_matrix = [satisfaction_values]
    payoffs = provider_expected_payoffs(satisfaction_matrix)
    
    print(f"Matrix {i+1}: {len(satisfaction_values)} providers")
    print(f"  Satisfactions: {[round(s, 3) for s in satisfaction_values]}")
    print(f"  All payoffs: {[round(p, 4) for p in payoffs]}")
    print(f"  Last provider payoff: {payoffs[-1]:.4f}")
    print()