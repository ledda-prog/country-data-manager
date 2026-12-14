# Validación · 14/12/2026

**16/16 pruebas aprobadas** en Linux con Python 3.12.16 y Tkinter 9.0 sobre una pantalla virtual Xvfb.

- Datos: CSV con BOM, columnas incorrectas, duplicados normalizados, valores inválidos, archivo inexistente.
- Dominio: búsqueda sin tildes, rangos inclusivos, ordenamiento sin alterar la lista original, estadísticas.
- Persistencia: altas/actualizaciones, edición externa y fallo de reemplazo. Se verifica que el CSV y la memoria no queden parcialmente actualizados y que se retiren los temporales de prueba.
- Consola: búsqueda y estadísticas desde una carpeta externa, usando un CSV temporal.
- GUI real: carga de tabla, búsqueda `PERU`, aplicación de filtros y mensaje de rango inválido.

## Captura

`docs/screenshots/gestion-paises.png`: captura real de Tkinter el 14/12/2026 con el CSV incluido y el filtro `america`; muestra 35 países. No se agregaron ni actualizaron registros. Se amplió la ventana a 1000×600 para facilitar la lectura.

## Reproducir

```bash
python -m unittest discover -s tests -v
# Linux sin escritorio, con Xvfb y Tkinter instalados:
xvfb-run -a python -m unittest discover -s tests -v
```

Sin pantalla, la prueba de GUI se omite explícitamente; CI usa una pantalla virtual para ejecutarla. Los resultados de otras versiones de Python se consultan en Actions.
