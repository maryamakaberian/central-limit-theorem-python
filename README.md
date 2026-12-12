
# Central Limit Theorem Explorer

An interactive Python application for exploring the Central
Limit Theorem through Monte Carlo simulations and comparing
numerical results with analytical predictions.

## Project Overview

The Central Limit Theorem (CLT) is one of the fundamental
results in probability theory and statistics. It explains
why the distribution of standardized sums of independent
and identically distributed random variables approaches
a standard normal distribution as the sample size increases,
provided that the parent distribution has finite, positive
variance.

In this project, I investigate this convergence numerically
for different probability distributions using Monte Carlo
simulations.

The project combines statistical analysis, numerical
simulation, data visualization, and an interactive
Streamlit application.


## Simulation Results

### Central Limit Theorem Convergence

The following figure illustrates how the distribution
of standardized sums approaches a standard normal
distribution as the sample size increases.

![CLT Convergence](images/clt_convergence.png)

### Comparison Between Theory and Simulation

The empirical mean, variance, skewness, and excess
kurtosis are compared with exact analytical predictions
and the standard normal reference values.

![Statistical Convergence](images/statistical_convergence.png)


## Mathematical Background

Let $X_1, X_2, \ldots, X_n$ be independent and identically
distributed random variables with mean $\mu$ and variance
$\sigma^2$.

The standardized sum is defined as

$$
Z_n = \frac{\sum_{i=1}^{n} X_i - n\mu}{\sigma\sqrt{n}}.
$$

According to the Central Limit Theorem,

$$
Z_n \xrightarrow{d} \mathcal{N}(0,1)
\quad \text{as} \quad n \to \infty.
$$

For every sample size, the theoretical mean and variance
of the standardized sum are

$$
\mathbb{E}[Z_n] = 0,
\qquad
\mathrm{Var}(Z_n) = 1.
$$

When the relevant higher moments exist, the skewness and
excess kurtosis satisfy

$$
\gamma_1(Z_n) = \frac{\gamma_1(X)}{\sqrt{n}}
$$

and

$$
\gamma_2(Z_n) = \frac{\gamma_2(X)}{n}.
$$

These analytical relationships are used to validate
the numerical simulation results.

## Supported Probability Distributions

| Distribution | Adjustable parameters |
|---|---|
| Uniform | Lower and upper bounds |
| Exponential | Rate parameter |
| Poisson | Rate parameter |
| Binomial | Number of trials and success probability |
| Normal | Mean and standard deviation |

## Simulation Methodology

For each selected sample size:

1. Generate independent random samples from the selected
   parent distribution.
2. Repeat the sampling process for a specified number
   of Monte Carlo experiments.
3. Calculate the sum of the random variables in each
   experiment.
4. Standardize the sums using the theoretical mean
   and variance of the parent distribution.
5. Calculate empirical mean, variance, skewness,
   and excess kurtosis.
6. Compare the empirical distribution with the standard
   normal distribution.
7. Compare empirical statistics with exact theoretical
   predictions.

## Interactive Streamlit Application

The application allows users to:

- Select between five probability distributions.
- Customize distribution parameters.
- Select multiple sample sizes.
- Adjust the number of Monte Carlo experiments.
- Set the random seed for reproducibility.
- Adjust the number of histogram bins.
- Visualize the convergence toward a standard normal
  distribution.
- Compare empirical and theoretical statistics.
- Explore the scaling of skewness and excess kurtosis.

## Results and Scientific Observations

The simulations illustrate several important statistical
properties.

### Mean and Variance

The theoretical mean and variance of standardized sums
are zero and one, respectively, for every sample size.

The empirical estimates fluctuate around these values
because of the finite number of Monte Carlo experiments.

### Skewness and Excess Kurtosis

For the distributions considered in this project,
skewness and excess kurtosis approach zero as the
sample size increases.

The analytical predictions are proportional to

$$
n^{-1/2}
$$

and

$$
n^{-1},
$$

respectively.

### Effect of Distribution Parameters

Changing the rate parameter of an exponential distribution
changes its mean and variance but does not change the
distribution of its standardized sums.

In contrast, changing the rate parameter of a Poisson
distribution affects the skewness and excess kurtosis
of its standardized sums.

### Normal Distribution as a Control Case

For a normal parent distribution, standardized sums
are exactly standard normally distributed for every
sample size.

This provides a useful control case for validating
the simulation.

### Sample Size vs. Number of Experiments

Increasing the sample size changes the distribution
of standardized sums toward its Gaussian limit.

Increasing the number of Monte Carlo experiments
improves the precision of the empirical estimates.

These two parameters have fundamentally different roles.

## Project Structure

```text
central-limit-theorem-python/
│
├── src/
│   ├── distributions.py
│   ├── simulation.py
│   ├── analysis.py
│   ├── visualization.py
│   ├── main.py
│   └── app.py
│
├── test.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

| Module | Description |
|---|---|
| distributions.py | Probability distribution definitions |
| simulation.py | Monte Carlo sampling and standardization |
| analysis.py | Empirical and theoretical statistics |
| visualization.py | Histograms and statistical convergence plots |
| main.py | Standalone simulation script |
| app.py | Interactive Streamlit application |
| test.ipynb | Exploratory calculations and development |

## Technologies Used

- Python
- NumPy
- SciPy
- Pandas
- Matplotlib
- Streamlit
- Jupyter Notebook
- Git and GitHub

## Installation

The project was developed using Python 3.10.20.

Clone the repository:

```bash
git clone https://github.com/maryamakaberian/central-limit-theorem-python.git
```

Navigate to the project directory:

```bash
cd central-limit-theorem-python
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Application

Launch the interactive Streamlit dashboard:

```bash
python -m streamlit run src/app.py
```

Alternatively, run the standalone simulation:

```bash
python src/main.py
```

## Limitations

- Empirical statistics are subject to finite sampling
  fluctuations.
- Agreement of the first four moments alone does not
  establish normality.
- Histogram appearance depends on the selected bin width.
- Discrete distributions may exhibit visible discreteness
  at small sample sizes.

## Motivation

With a background in theoretical and statistical physics,
I developed this project to strengthen my practical skills
in Python, statistical data analysis, numerical simulation,
and interactive data visualization.

My goal was to connect mathematical concepts with
computational experiments and explore how theoretical
predictions can be investigated using simulated data.

## Author

**Maryam Akaberian, PhD in Physics**

Interested in statistical modeling, scientific computing,
data analysis, and machine learning.

[GitHub Profile](https://github.com/maryamakaberian)
