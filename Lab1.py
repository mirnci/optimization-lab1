import numpy as np
import matplotlib.pyplot as plt

# ------------------------- ФУНКЦИЯ И ПРОИЗВОДНЫЕ -------------------------
def f(x):
    return x**4 + np.exp(-x)

def df(x):
    return 4*x**3 - np.exp(-x)

def d2f(x):
    return 12*x**2 + np.exp(-x)


# ------------------------- МЕТОД 0-ГО ПОРЯДКА — ДИХОТОМИЯ -------------------------
def dichotomy(a, b, eps=1e-6, delta=1e-7):
    iterations = 0
    while b - a > eps:
        x1 = (a + b)/2 - delta
        x2 = (a + b)/2 + delta
        
        if f(x1) < f(x2):
            b = x2
        else:
            a = x1
        
        iterations += 1

    x_min = (a + b) / 2
    return x_min, f(x_min), iterations


# ------------------------- МЕТОД 1-ГО ПОРЯДКА — МЕТОД ЛОМАНЫХ (ХОРД) -------------------------
def secant_method(x0, x1, eps=1e-6):
    iterations = 0
    while abs(x1 - x0) > eps:
        fprime_x0 = df(x0)
        fprime_x1 = df(x1)
        
        x2 = x1 - fprime_x1 * (x1 - x0) / (fprime_x1 - fprime_x0)

        x0, x1 = x1, x2
        iterations += 1

    return x1, f(x1), iterations


# ------------------------- МЕТОД 2-ГО ПОРЯДКА — НЬЮТОН -------------------------
def newton_method(x0, eps=1e-6):
    iterations = 0
    while True:
        x1 = x0 - df(x0)/d2f(x0)
        iterations += 1
        if abs(x1 - x0) < eps:
            return x1, f(x1), iterations
        x0 = x1


# ------------------------- ГРАФИКИ -------------------------
x = np.linspace(0, 1, 400)
y = f(x)
dy = df(x)

plt.figure(figsize=(10,5))
plt.plot(x, y, label="f(x)")
plt.plot(x, dy, label="f'(x)")
plt.grid()
plt.legend()
plt.xlabel("x")
plt.ylabel("y")
plt.title("Графики функции и производной")
plt.show()

# ------------------------- ЗАПУСК МЕТОДОВ -------------------------
xmin_d, fmin_d, it_d = dichotomy(0, 1)
xmin_s, fmin_s, it_s = secant_method(0, 1)
xmin_n, fmin_n, it_n = newton_method(0)

print("Метод дихотомии:", xmin_d, fmin_d, it_d)
print("Метод ломаных:", xmin_s, fmin_s, it_s)
print("Метод Ньютона:", xmin_n, fmin_n, it_n)