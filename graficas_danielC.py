import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from bokeh.plotting import figure, show

años = ["2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024"]

tuberculosis = np.array([32.86, 6.59,  0.00, 16.52, 0.00, 16.52, 24.10, 16.10])
vih          = np.array([ 0.00, 9.46,  6.59,  8.26, 0.00,  8.26,  8.00, 32.20])
dengue       = np.array([ 0.00, 0.00,  0.00,  0.00, 0.00,  0.00,  8.00, 144.80])

df = pd.DataFrame({
    "Año": años,
    "Tuberculosis": tuberculosis,
    "VIH": vih,
    "Dengue": dengue
})

while True:
    print("\nMENU")
    print("1. Grafica de Tuberculosis")
    print("2. Grafica de VIH")
    print("3. Grafica de Dengue")
    print("4. Grafica combinada")
    print("5. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        plt.barh(df["Año"], df["Tuberculosis"], color="steelblue")
        plt.title("Incidencia de Tuberculosis (2017-2024)")
        plt.xlabel("Casos por 100.000 hab.")
        plt.ylabel("Año")
        plt.tight_layout()
        plt.show()

    elif opcion == "2":
        grafica = figure(
            y_range=años,
            title="Incidencia de VIH (2017-2024)",
            width=700,
            height=380
        )
        grafica.hbar(y=años, right=list(vih), height=0.5, color="seagreen")
        grafica.xaxis.axis_label = "Casos por 100.000 hab."
        show(grafica)

    elif opcion == "3":
        plt.plot(df["Año"], df["Dengue"], marker="o", color="tomato")
        plt.title("Incidencia de Dengue (2017-2024)")
        plt.xlabel("Año")
        plt.ylabel("Casos por 100.000 hab.")
        plt.tight_layout()
        plt.show()

    elif opcion == "4":
        plt.plot(df["Año"], df["Tuberculosis"], marker="o", label="Tuberculosis")
        plt.plot(df["Año"], df["VIH"],          marker="s", label="VIH")
        plt.plot(df["Año"], df["Dengue"],       marker="^", label="Dengue")
        plt.title("Comparativa de enfermedades (2017-2024)")
        plt.xlabel("Año")
        plt.ylabel("Casos por 100.000 hab.")
        plt.legend()
        plt.tight_layout()
        plt.show()

    elif opcion == "5":
        print("Hasta luego!")
        break

    else:
        print("Opcion no valida. Intente de nuevo.")