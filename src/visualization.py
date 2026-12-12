
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


def plot_histogram(data, bins=50):

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.hist(
        data,
        bins=bins,
        density=True,
        alpha=0.7,
        edgecolor="black"
    )

    ax.set_xlabel("Random variable")
    ax.set_ylabel("Probability density")
    ax.set_title("Empirical distribution")

    fig.tight_layout()

    return fig, ax

def plot_clt_convergence(results, n_values, bins=50):

    n_cols = 2
    n_rows = int(np.ceil(len(n_values) / n_cols))

    fig, axes = plt.subplots(
        n_rows, n_cols,
        figsize=(12, 4 * n_rows),
        sharex=True,
        sharey=True
    )

    axes = axes.flatten()

    x = np.linspace(-5, 5, 100)
    y = norm.pdf(x)

    for i in range(len(n_values)):

        n = n_values[i]
        ax = axes[i]

        ax.hist(results[n],
                bins=bins,
                density=True,
                alpha=0.7,
                label="Simulation")

        ax.plot(x, y, color="red", label="Standard normal")

        ax.set_xlabel("Standardized sums")
        ax.set_ylabel("Probability density")
        ax.set_title(f"Distribution for n = {n}")
        ax.set_xlim(-5, 5)

        ax.legend()

    for i in range(len(n_values), len(axes)):
        axes[i].set_visible(False)

    plt.tight_layout()

    return fig

















def plot_statistics_convergence(df, ncols=2):

    # Calculate the required number of subplots
    n_plots = len(df.columns)
    ncols = min(ncols, n_plots)
    nrows = int(np.ceil(n_plots / ncols))

    fig, axes = plt.subplots(
        nrows=nrows,
        ncols=ncols,
        figsize=(6 * ncols, 4 * nrows),
        squeeze=False
    )

    axes = axes.flatten()

    gaussian_reference = {
        "Mean": 0,
        "Variance": 1,
        "Skewness": 0,
        "Excess kurtosis": 0
    }

    for i, column in enumerate(df.columns):

        ax = axes[i]

        # Plot the numerical results
        ax.plot(
            df.index,
            df[column],
            marker="o",
            linewidth=2,
            label="Simulation"
        )

        # Add the Gaussian reference line
        if column in gaussian_reference:

            ax.axhline(
                y=gaussian_reference[column],
                color="red",
                linestyle="--",
                linewidth=2,
                label="Gaussian reference"
            )

        # Set the title and axis labels
        ax.set_title(column)
        ax.set_xlabel("Number of random variables (n)")
        ax.set_ylabel(column)

        ax.grid(alpha=0.3)
        ax.legend()

    # Hide unused subplots
    for i in range(n_plots, len(axes)):
        axes[i].set_visible(False)

    fig.tight_layout()

    return fig, axes





def plot_statistics_convergence(df_statistics, df_theoretical):

    gaussian_reference = {
        "Mean": 0,
        "Variance": 1,
        "Skewness": 0,
        "Excess kurtosis": 0
    }

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))

    axes = axes.flatten()

    columns = df_statistics.columns

    for i in range(len(columns)):

        column = columns[i]
        ax = axes[i]

        x = df_statistics.index
        y = df_statistics[column]

        # Monte Carlo simulation
        ax.plot(
            x, y,
            marker="o",
            label="Simulation"
        )

        # Theoretical prediction
        ax.plot(
            df_theoretical.index,
            df_theoretical[column],
            color="green",
            linestyle="-.",
            label="Theory"
        )

        # Gaussian reference
        ax.axhline(
            y=gaussian_reference[column],
            color="red",
            linestyle="--",
            label="Gaussian reference"
        )

        ax.set_xlabel("Number of samples (n)")
        ax.set_ylabel(column)
        ax.set_title(f"Convergence of {column}")

        ax.legend()
        ax.grid(alpha=0.2)

    plt.tight_layout()

    return fig
