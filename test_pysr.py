#Prueba de que PySR funciona
import numpy as np
from pysr import PySRRegressor
rng = np.random.default_rng(0)
X = rng.uniform(-3, 3, size=(100, 1))
y = 2.5 * X[:, 0] ** 2 - 1.0
model = PySRRegressor(niterations=10, binary_operators=["+", "-", "*"])
model.fit(X, y)
print(model.sympy())
