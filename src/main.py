
from distributions import (
    uniform_distribution,
    exponential_distribution,
    poisson_distribution,
    binomial_distribution,
    normal_distribution
)

from simulation import standardize_sums_diff_n
from analysis import analyze_convergence
import matplotlib.pyplot as plt
from visualization import plot_clt_convergence


# Select a distribution

distributions = {
    "Uniform": uniform_distribution(a=0, b=4),
    "Exponential": exponential_distribution(lam=2),
    "Poisson": poisson_distribution(lam=4),
    "Binomial": binomial_distribution(k=10, p=0.3),
    "Normal": normal_distribution(mu=0, sigma=1)
}

distribution_name = "Exponential"
distribution = distributions[distribution_name]


# Simulation parameters

n_values = [1, 5, 10, 100]
n_experiments = 10000


# Generate standardized sums

results = standardize_sums_diff_n(
    n_values,
    distribution,
    n_experiments
)


# Analyze the results

df_statistics = analyze_convergence(results)

print(df_statistics.round(4))


fig = plot_clt_convergence(results, n_values)

plt.show()