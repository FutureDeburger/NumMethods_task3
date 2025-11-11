import numpy as np
from matplotlib import pyplot as plt


def cauchy(f, u0, x0, xn, h):

    x = x0
    u = np.array(u0, dtype=float)

    x_points = []
    y_points = []

    while x <= xn:

        x_points.append(x)
        y_points.append(u[0])

        step1 = f(x, u)
        u_pred = u + h * np.array(step1)

        step2 = f(x + h, u_pred)
        k_avg = (np.array(step1) + np.array(step2)) / 2

        u_next = u + h * k_avg

        u = u_next
        x += h

    return np.array(x_points), np.array(y_points)


def f(x, u):
    y, y_prime, y_double_prime = u
    return [y_prime, y_double_prime, -y - x * y_prime]


if __name__ == '__main__':
    u0 = [1.0, 0.0, 0.0]
    x0, xn = 0, 10
    h = 0.01

    x_points, y_points = cauchy(f, u0, x0, xn, h)

    print("\nПервые 5 точек:")
    print("n\tx\t\ty(x)")
    print("-" * 30)
    for n in range(5):
        print(f"{n}\t{x_points[n]:.2f}\t\t{y_points[n]:.6f}")

    print("\nПоследние 5 точек:")
    print("n\tx\t\ty(x)")
    print("-" * 30)
    for i in range(-5, 0):
        print(f"{len(x_points) + i}\t{x_points[i]:.2f}\t\t{y_points[i]:.6f}")

    plt.figure(figsize=(8, 4))
    plt.plot(x_points, y_points, 'b-', linewidth=1, label="Интегральная кривая: y''' + x·y' + y = 0")
    plt.xlabel('x')
    plt.ylabel('y(x)')
    plt.title('Полученная интегральная кривая')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.show()