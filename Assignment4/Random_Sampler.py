import numpy as np
import matplotlib.pyplot as plt
from scipy.special import erf, erfinv

def gaussian_cdf(x, mean, std):
    return 0.5 * (1 + erf((x - mean) / (std * np.sqrt(2))))

def inverse_gaussian_cdf(p, mean, std):
    return mean + std * np.sqrt(2) * erfinv(2 * p - 1)

def normalize(samples, a, b):
    return (samples - a) / (b - a)

def gaussian_sampler(mean, std, a, b, n_samples):
    uniform_samples = np.random.uniform(gaussian_cdf(a, mean, std), gaussian_cdf(b, mean, std), n_samples)
    gaussian_samples = inverse_gaussian_cdf(uniform_samples, mean, std)
    normalized_samples = normalize(gaussian_samples, a, b)
    return normalized_samples

# User inputs
mean = float(input("Enter the mean of the Gaussian distribution: "))
std = float(input("Enter the standard deviation of the Gaussian distribution: "))
a = float(input("Enter the lower bound of the interval [a, b]: "))
b = float(input("Enter the upper bound of the interval [a, b]: "))
n_samples = int(input("Enter the number of samples to generate: "))

# Generate samples
samples = gaussian_sampler(mean, std, a, b, n_samples)

# Plot histogram
plt.hist(samples, bins=30, density=True, alpha=0.6, color='g')
plt.title('Histogram of Gaussian Samples (Normalized)')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.grid(True)
plt.show()
