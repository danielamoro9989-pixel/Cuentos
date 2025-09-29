A = set(data2.iloc[:, 0])
R = {}

for recurso in A:
    for estacion in data2.columns:
        try:
            recurso_data = data2[data2['Recursos'] == recurso].iloc[0]
            for estacion, valor in recurso_data.items():
                if estacion != 'Recursos':
                    # print(valor)
                    R[(recurso, estacion)] = valor
        except KeyError:
            print(f"Recurso '{recurso}' o Estación '{estacion}' no encontrado.")
# Mostrar los valores obtenidos
for key, value in R.items():
    print(f"{key}: {value}")