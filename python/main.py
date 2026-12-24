"""Convergence of Euler and RK4 for a normalized first-order decay model."""
import math


def integrate(method, steps, duration=2.0):
    if steps < 1 or duration <= 0:
        raise ValueError("positive steps and duration required")
    dt = duration / steps
    y = 1.0
    for _ in range(steps):
        if method == "Euler":
            y -= dt * y
        elif method == "RK4":
            k1 = -y
            k2 = -(y + dt*k1/2)
            k3 = -(y + dt*k2/2)
            k4 = -(y + dt*k3)
            y += dt*(k1 + 2*k2 + 2*k3 + k4)/6
        else:
            raise ValueError("unknown method")
    return y


def main():
    print("method,dt,absolute_error,observed_order")
    for method in ("Euler", "RK4"):
        previous = None
        for n in (10, 20, 40, 80):
            error = abs(integrate(method, n) - math.exp(-2))
            order = "" if previous is None else f"{math.log2(previous/error):.4f}"
            print(f"{method},{2/n},{error:.8g},{order}")
            previous = error


if __name__ == "__main__":
    main()
