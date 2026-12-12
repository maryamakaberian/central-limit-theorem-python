
import streamlit as st
import matplotlib.pyplot as plt
from pathlib import Path

from distributions import (
    uniform_distribution,
    exponential_distribution,
    poisson_distribution,
    binomial_distribution,
    normal_distribution
)

from simulation import standardize_sums_diff_n

from analysis import (
    analyze_convergence,
    calculate_theoretical_statistics
)

from visualization import (
    plot_clt_convergence,
    plot_statistics_convergence
)


# --------------------------------------------------
# Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Central Limit Theorem Explorer",
    page_icon="📊",
    layout="wide"
)

st.title("Central Limit Theorem Explorer")

st.write(
    "Explore how standardized sums converge to a normal "
    "distribution through Monte Carlo simulations and "
    "compare numerical results with theoretical predictions."
)


# --------------------------------------------------
# Create images directory
# --------------------------------------------------

images_dir = Path(__file__).resolve().parent.parent / "images"
images_dir.mkdir(exist_ok=True)


# --------------------------------------------------
# Sidebar: Distribution selection
# --------------------------------------------------

st.sidebar.header("Distribution Settings")

distribution_name = st.sidebar.selectbox(
    "Choose the distribution:",
    options=[
        "Uniform",
        "Exponential",
        "Poisson",
        "Binomial",
        "Normal"
    ],
    index=1
)


# --------------------------------------------------
# Customizable distribution parameters
# --------------------------------------------------

if distribution_name == "Uniform":

    a = st.sidebar.number_input(
        "Lower bound (a):",
        value=0.0,
        step=0.5
    )

    b = st.sidebar.number_input(
        "Upper bound (b):",
        value=4.0,
        step=0.5
    )

    if b <= a:
        st.warning(
            "The upper bound must be greater than the lower bound."
        )
        st.stop()

    distribution = uniform_distribution(a=a, b=b)


elif distribution_name == "Exponential":

    lam = st.sidebar.slider(
        "Exponential rate (λ):",
        min_value=0.1,
        max_value=10.0,
        value=2.0,
        step=0.1
    )

    distribution = exponential_distribution(lam=lam)


elif distribution_name == "Poisson":

    lam = st.sidebar.slider(
        "Poisson rate (λ):",
        min_value=0.1,
        max_value=20.0,
        value=4.0,
        step=0.1
    )

    distribution = poisson_distribution(lam=lam)


elif distribution_name == "Binomial":

    k = st.sidebar.slider(
        "Number of trials (k):",
        min_value=1,
        max_value=100,
        value=10,
        step=1
    )

    p = st.sidebar.slider(
        "Success probability (p):",
        min_value=0.01,
        max_value=0.99,
        value=0.30,
        step=0.01
    )

    distribution = binomial_distribution(k=k, p=p)


elif distribution_name == "Normal":

    mu = st.sidebar.number_input(
        "Mean (μ):",
        value=0.0,
        step=0.5
    )

    sigma = st.sidebar.slider(
        "Standard deviation (σ):",
        min_value=0.1,
        max_value=10.0,
        value=1.0,
        step=0.1
    )

    distribution = normal_distribution(mu=mu, sigma=sigma)


# --------------------------------------------------
# Sidebar: Simulation settings
# --------------------------------------------------

st.sidebar.divider()

st.sidebar.header("Simulation Settings")

n_experiments = st.sidebar.slider(
    "Number of experiments:",
    min_value=1000,
    max_value=50000,
    value=10000,
    step=1000
)

n_values = st.sidebar.multiselect(
    "Number of samples per experiment (n):",
    options=[1, 5, 10, 20, 30, 50, 100],
    default=[1, 5, 30, 100]
)

seed = st.sidebar.number_input(
    "Random seed:",
    min_value=0,
    max_value=10000,
    value=42,
    step=1
)

bins = st.sidebar.slider(
    "Number of histogram bins:",
    min_value=10,
    max_value=100,
    value=50,
    step=10
)

save_figures = st.sidebar.checkbox(
    "Save figures to images folder",
    value=False
)


# --------------------------------------------------
# Validate user inputs
# --------------------------------------------------

if len(n_values) == 0:
    st.warning("Please select at least one value of n.")
    st.stop()

n_values = sorted(n_values)


# --------------------------------------------------
# Parent distribution statistics
# --------------------------------------------------

st.subheader(f"Parent Distribution: {distribution_name}")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Theoretical Mean",
    round(distribution.mean(), 4)
)

col2.metric(
    "Theoretical Variance",
    round(distribution.var(), 4)
)

col3.metric(
    "Standard Deviation",
    round(distribution.std(), 4)
)

col4.metric(
    "Number of Experiments",
    f"{n_experiments:,}"
)

st.divider()


# --------------------------------------------------
# Monte Carlo simulation
# --------------------------------------------------

results = standardize_sums_diff_n(
    n_values,
    distribution,
    n_experiments,
    seed
)


# --------------------------------------------------
# Histogram visualization
# --------------------------------------------------

st.subheader("Convergence to the Normal Distribution")

st.write(
    "Compare the empirical distributions of standardized "
    "sums with the standard normal distribution."
)

fig = plot_clt_convergence(
    results,
    n_values,
    bins=bins
)

st.pyplot(fig)

if save_figures:

    fig.savefig(
        images_dir / "clt_convergence.png",
        dpi=300,
        bbox_inches="tight"
    )

plt.close(fig)

st.divider()


# --------------------------------------------------
# Statistical analysis
# --------------------------------------------------

df_statistics = analyze_convergence(results)

df_theoretical = calculate_theoretical_statistics(
    distribution,
    n_values
)


# --------------------------------------------------
# Display empirical and theoretical statistics
# --------------------------------------------------

col1, col2 = st.columns(2)

with col1:

    st.subheader("Simulation Results")

    st.dataframe(df_statistics.round(4))

with col2:

    st.subheader("Theoretical Predictions")

    st.dataframe(df_theoretical.round(4))

st.caption(
    "Standard normal reference: Mean = 0, Variance = 1, "
    "Skewness = 0, Excess Kurtosis = 0."
)

st.divider()


# --------------------------------------------------
# Comparison between theory and simulation
# --------------------------------------------------

st.subheader("Comparison Between Theory and Simulation")

fig_statistics = plot_statistics_convergence(
    df_statistics,
    df_theoretical
)

st.pyplot(fig_statistics)

if save_figures:

    fig_statistics.savefig(
        images_dir / "statistical_convergence.png",
        dpi=300,
        bbox_inches="tight"
    )

plt.close(fig_statistics)

if save_figures:
    st.sidebar.success("Both figures saved successfully.")

st.divider()


# --------------------------------------------------
# Scientific interpretation
# --------------------------------------------------

st.subheader("Understanding the Results")

st.markdown(
    """
    Let X represent a random variable drawn from the
    selected parent distribution.

    The standardized sum is constructed from n independent
    and identically distributed random variables.
    """
)

st.latex(
    r"Z_n = \frac{\sum_{i=1}^{n} X_i - n\mu}{\sigma\sqrt{n}}"
)

st.markdown(
    """
    - **Mean:** The theoretical mean of standardized sums
      is zero for every sample size.

    - **Variance:** The theoretical variance is one
      for every sample size.

    - **Skewness:** The skewness of standardized sums
      scales as the inverse square root of n.

    - **Excess kurtosis:** The excess kurtosis of standardized
      sums scales as the inverse of n.
    """
)

st.latex(
    r"\gamma_1(Z_n) = \frac{\gamma_1(X)}{\sqrt{n}}"
)

st.latex(
    r"\gamma_2(Z_n) = \frac{\gamma_2(X)}{n}"
)

st.info(
    "Increasing the sample size n demonstrates convergence "
    "toward a standard normal distribution. Increasing the "
    "number of experiments improves the precision of the "
    "empirical estimates. For a normal parent distribution, "
    "the standardized sums are already normally distributed "
    "for every n."
)

st.caption(
    "Agreement of the first four moments alone does not "
    "establish normality."
)
