import numpy as np

def generate_samples(distribution, n, n_experiments, seed = 42):
    rng = np.random.default_rng(seed)
    
    samples = distribution.rvs(
        size = (n_experiments, n),
        random_state = rng
    )
    
    return samples

def calculate_sums(samples):
    sums = np.sum(samples, axis = 1)
    return sums

def standardize_sums(sums, distribution, n):
    """Standardize the sums using theoretical moments."""

    mu = distribution.mean()
    variance = distribution.var()

    standardized_sums = (sums - n * mu) / np.sqrt(n * variance)

    return standardized_sums

def standardize_sums_diff_n(
    n_values, distribution, n_experiments, seed=42
):
    """Simulate standardized sums for different values of n."""

    sums_diff_n = {}

    for n in n_values:

        samples = generate_samples(
            distribution, n, n_experiments, seed=seed
        )

        sums = calculate_sums(samples)

        standardized = standardize_sums(
            sums, distribution, n
        )

        sums_diff_n[n] = standardized

    return sums_diff_n

    