
import numpy as np
from scipy import stats
import pandas as pd


def calculate_statistics(data):

    mean = np.mean(data)
    variance = np.var(data)

    skewness = stats.skew(data)

    kurtosis = stats.kurtosis(
        data,
        fisher=True
    )

    statistics = {
        "Mean": mean,
        "Variance": variance,
        "Skewness": skewness,
        "Excess kurtosis": kurtosis
    }

    return statistics


def analyze_convergence(results):

    statistics_list = []

    for n, data in results.items():

        statistics = calculate_statistics(data)

        statistics["n"] = n

        statistics_list.append(statistics)

    df = pd.DataFrame(statistics_list)

    df = df.set_index("n").sort_index()

    return df


def calculate_theoretical_statistics(distribution, n_values):

    n_values = np.array(n_values)

    skewness, kurtosis = distribution.stats(moments="sk")

    theoretical_skewness = skewness / np.sqrt(n_values)
    theoretical_kurtosis = kurtosis / n_values

    df_theoretical = pd.DataFrame({
        "n": n_values,
        "Mean": 0,
        "Variance": 1,
        "Skewness": theoretical_skewness,
        "Excess kurtosis": theoretical_kurtosis
    })

    df_theoretical = df_theoretical.set_index("n").sort_index()

    return df_theoretical