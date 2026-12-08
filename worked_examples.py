from math import comb, isclose, log
from random import Random
from statistics import NormalDist, mean, pstdev


def binomial_mass(successes, trials, probability):
    return comb(trials, successes) * probability ** successes * (1 - probability) ** (trials - successes)


def main():
    rng = Random(42)
    exact_five = binomial_mass(5, 30, 1 / 6)
    normal = NormalDist(mu=50, sigma=5)
    within_one_sd = normal.cdf(55) - normal.cdf(45)
    at_least_eight = sum(binomial_mass(k, 15, 0.5) for k in range(8, 16))
    rolls = [rng.randint(1, 6) for _ in range(30)]
    histogram = [0] * 10
    for _ in range(100):
        histogram[int(rng.random() * 10)] += 1
    observations = [40, 45, 50, 55, 60]
    standardized = [(value - mean(observations)) / pstdev(observations) for value in observations]
    positive_values = [1, 5, 20, 100]

    print(f"Exactly five threes in 30 rolls: {exact_five:.4%}")
    print(f"Number of threes in the seeded example: {rolls.count(3)}")
    print(f"Uniform histogram counts: {histogram}")
    print(f"Normal probability between 45 and 55: {within_one_sd:.4%}")
    print(f"Standardized values: {[round(value, 3) for value in standardized]}")
    print("A fair die assigns probability 1/6 to each face.")
    print(f"At least 8 successes in 15 fair trials: {at_least_eight:.2%}")
    print(f"Log-transformed positive values: {[round(log(value), 3) for value in positive_values]}")
    assert sum(histogram) == 100
    assert isclose(mean(standardized), 0, abs_tol=1e-12)
    assert isclose(pstdev(standardized), 1)
    assert isclose(at_least_eight, 0.5)


if __name__ == "__main__":
    main()
