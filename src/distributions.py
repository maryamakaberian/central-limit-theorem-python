
from scipy import stats


def uniform_distribution(a, b):
    """Create a continuous uniform distribution on [a, b]."""
    distribution = stats.uniform(
        loc=a,
        scale=b-a
    )

    return distribution


def exponential_distribution(lam):
    """Create an exponential distribution with rate lam."""
    distribution = stats.expon(
        loc=0,
        scale=1/lam
    )

    return distribution


def poisson_distribution(lam):
    """Create a Poisson distribution with mean lam."""
    distribution = stats.poisson(
        mu=lam
    )

    return distribution


def binomial_distribution(k, p):
    """Create a binomial distribution with k trials."""
    distribution = stats.binom(
        n=k,
        p=p
    )

    return distribution


def normal_distribution(mu, sigma):
    """Create a normal distribution with mean mu and std sigma."""
    distribution = stats.norm(
        loc=mu,
        scale=sigma
    )

    return distribution
