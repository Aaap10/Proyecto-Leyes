#Comprobación de librerias
import importlib, sys
print("Python", sys.version.split()[0])
paquetes = ["numpy", "scipy", "matplotlib", "sympy", "sklearn", "pandas",
            "gymnasium", "pytest", "joblib", "tqdm"]
for p in paquetes:
    try:
        m = importlib.import_module(p)
        print(f"OK     {p:12s} {getattr(m, '__version__', 'sin version')}")
    except Exception as e:
        print(f"FALLA  {p}: {e}")
