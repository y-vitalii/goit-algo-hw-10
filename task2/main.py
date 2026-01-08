import random
import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi


def f(x):
    return x ** 2


def monte_carlo_integral(a, b, n_points=150000, seed=42):
    random.seed(seed)

    y_max = f(b)  # на [0,2] максимум f(x) = f(2) = 4
    rect_area = (b - a) * y_max

    inside = 0
    for _ in range(n_points):
        x = random.uniform(a, b)
        y = random.uniform(0, y_max)
        if y <= f(x):
            inside += 1

    return (inside / n_points) * rect_area


def plot_graph(a, b):
    x = np.linspace(a - 0.5, b + 0.5, 400)
    y = f(x)

    fig, ax = plt.subplots()
    ax.plot(x, y, "r", linewidth=2)

    ix = np.linspace(a, b, 200)
    iy = f(ix)
    ax.fill_between(ix, iy, color="gray", alpha=0.3)

    ax.axvline(x=a, color="gray", linestyle="--")
    ax.axvline(x=b, color="gray", linestyle="--")

    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.2])
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title(f"Інтегрування f(x)=x^2 від {a} до {b}")
    ax.grid(True)
    plt.show()


def main():
    a, b = 0, 2

    plot_graph(a, b)

    mc_value = monte_carlo_integral(a, b, n_points=150000, seed=42)

    quad_value, quad_error = spi.quad(f, a, b)

    analytic_value = (b ** 3 - a ** 3) / 3

    print("Results")
    print(f"Monte Carlo: {mc_value}")
    print(f"quad:        {quad_value}, quad_error: {quad_error}")
    print(f"Analytic:    {analytic_value}")

    print("\nDifferences")
    print(f"MC   = {abs(mc_value - analytic_value)}")
    print(f"quad = {abs(quad_value - analytic_value)}")


if __name__ == "__main__":
    main()
