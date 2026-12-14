# Arquitectura y organización

## Recorrido de los datos

`paises.csv` → `cargar_paises` → registros Python → búsquedas/filtros/ordenamiento/estadísticas → consola o Tkinter.

Las interfaces comparten funciones de dominio. Las altas y actualizaciones validan los datos, escriben un temporal en la misma carpeta y reemplazan el CSV con `os.replace` solamente si el archivo persistido coincide con el estado cargado. Si otro proceso lo cambió, se rechaza la operación para evitar sobrescribirlo.

## Directorios

| Ubicación | Responsabilidad |
| --- | --- |
| `paises.py` | Dominio, persistencia, CLI y Tkinter; punto de entrada original |
| `paises.csv` | Datos académicos incluidos, sin modificación durante la verificación |
| `Informe_TPI_Programacion_1.pdf` | Informe original, conservado en su ruta |
| `tests/` | Pruebas de dominio, datos, CLI y GUI |
| `docs/screenshots/` | Capturas reales |
| `.github/workflows/` | Pruebas y publicación de versión de código fuente verificada |

Se mantienen las rutas de entrada y datos para conservar compatibilidad con el material académico y el video. La documentación nueva se organiza en `docs/`.

## Usar datos propios

```bash
python paises.py --csv /ruta/a/mis-paises.csv
python paises.py --gui --csv /ruta/a/mis-paises.csv
```

Encabezados exactos: `nombre,poblacion,superficie,continente`. Población entera no negativa y superficie entera mayor que cero. Un archivo inexistente comienza vacío. Para probar modificaciones sin alterar el conjunto incluido, usar una copia del CSV.

## Límites

Es una aplicación educativa local. Los datos incluidos son una muestra académica y no se mantienen como fuente estadística actualizada. No hay servidor, autenticación ni base de datos concurrente. La comparación previa al guardado reduce sobrescrituras accidentales, pero no reemplaza un sistema transaccional para múltiples escritores simultáneos.

## Créditos

Los créditos completos de Ignacio Ledda, Santiago Zorrilla, Diego Robledo, Máximo Quiroga y los docentes se mantienen en el README. La rama `entrega-academica`, el PDF y el video conservan el contexto original.
