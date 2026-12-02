"""WP35 finite reference arithmetic; not a microscopic simulation."""
from fractions import Fraction
from math import erf, exp, isfinite, log, sqrt


def overlap_integral(rate_a, rate_b, attenuation_a=1, attenuation_b=1):
    """Integral over common past, given attenuation to the earlier endpoint."""
    a, b, x, y = map(Fraction, (rate_a, rate_b, attenuation_a, attenuation_b))
    if min(a, b) <= 0 or not (0 < x <= 1 and 0 < y <= 1) or max(x, y) != 1:
        raise ValueError("positive rates; at least one endpoint is earlier")
    return x * y / (a + b)


def polynomial_budget(n, d, k, m, epsilon=1.0):
    """Dimension factors only, omitting uncalibrated model constants."""
    if not all(type(x) is int for x in (n, d, k, m)):
        raise ValueError("integer sizes required")
    if n <= 0 or d <= 0 or not 1 <= k < n / 4 or not 0 <= m <= d:
        raise ValueError("outside mode/count contract")
    if not isfinite(epsilon) or not 0 < epsilon <= 1:
        raise ValueError("positive evidence required")
    return (
        m**1.5 * n**(-1/8) / epsilon,
        d*k*n**(-1/2) / epsilon,
        d*d*n**(-1/2) / epsilon,
        d*d*k*k/n**2 / epsilon,
        d**3*k*n**(-1.5) / epsilon,
    )


def fixed_width_rho(half_width, noise_variance):
    if not all(isfinite(x) and x > 0 for x in (half_width, noise_variance)):
        raise ValueError("positive finite width and variance")
    return erf(half_width / sqrt(2 * noise_variance))


def growing_width(m, observation_variance):
    if type(m) is not int or m < 1 or not isfinite(observation_variance) or observation_variance <= 0:
        raise ValueError("positive size and variance")
    return sqrt(2 * observation_variance * log(4*m))


def union_evidence_lower(m, half_width, observation_variance):
    if type(m) is not int or m < 1 or not all(
        isfinite(x) and x > 0 for x in (half_width, observation_variance)
    ):
        raise ValueError("positive size, width and variance")
    return max(0.0, 1 - 2*m*exp(-half_width**2/(2*observation_variance)))
