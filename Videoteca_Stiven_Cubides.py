def contar_titulos_destacados(catalogo, umbral_calificacion, anio_limite):
    contador = 0
    
    for nombre, anio_lanzamiento, calificacion, genero in catalogo:
        if calificacion >= umbral_calificacion and anio_lanzamiento >= anio_limite:
            contador += 1
            
    return contador


# Matriz con 8 títulos: [Título, Año de lanzamiento, Calificación, Género]
videoteca = [
    ["Dune: Parte Dos", 2024, 9.0, "Ciencia Ficción"],
    ["El Padrino", 1972, 9.5, "Drama"],
    ["Oppenheimer", 2023, 8.6, "Biografía"],
    ["Spider-Man: A través del Spider-Verso", 2023, 8.9, "Animación"],
    ["Matrix", 1999, 8.7, "Ciencia Ficción"],
    ["Interstellar", 2014, 8.7, "Ciencia Ficción"],
    ["Furiosa", 2024, 7.6, "Acción"],
    ["Inside Out 2", 2024, 8.1, "Animación"]
]

calificacion_minima = 8.5
anio_minimo = 2020

total_cumplen = contar_titulos_destacados(videoteca, calificacion_minima, anio_minimo)

print(f"Criterios -> Calificación >= {calificacion_minima} y Año >= {anio_minimo}")
print(f"Número total de títulos que cumplen con ambos criterios: {total_cumplen}")
