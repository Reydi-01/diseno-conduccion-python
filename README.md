# Diseño hidráulico de líneas de conducción a presión con Python

Proyecto final de la asignatura Programación en Python, Maestría en Cómputo Aplicado, Colegio de Postgraduados, Campus Montecillo.

**Autor:** Reydi Alexai Palacios Sánchez

El notebook selecciona el material, la clase y el diámetro de una línea de conducción a presión para agua potable o riego. Evalúa un catálogo de 137 tuberías de PVC y PEAD, descarta las que no cumplen los límites de velocidad y presión de la norma y ordena las restantes por costo total (tubería, válvulas y energía de bombeo). Resuelve dos casos: sin bomba, con cálculo de la potencia y del motor comercial, y con una bomba existente, con su punto de operación.

## Contenido

| Archivo o carpeta | Descripción |
|---|---|
| `PalaciosReydi_diseñoconduccion.ipynb` | Notebook con las funciones de cálculo, la validación, el algoritmo de selección y la interfaz con ipywidgets |
| `PalaciosReydi_documento_proyecto_final.pdf` | Documento del proyecto: planteamiento, metodología, resultados y conclusiones |
| `datos/` | Diez archivos CSV con los catálogos y parámetros; `LEEME.md` describe cada archivo y `REFERENCIAS.md` sus fuentes |
| `diagramas/` | Esquema del problema y diagrama de flujo del algoritmo, con los scripts de Matplotlib que los generan |

## Ejecución

Se requiere Python 3.10 o posterior con NumPy, pandas, Matplotlib, ipywidgets y JupyterLab. El proyecto se desarrolló con NumPy 2.2.6, pandas 2.3.3, Matplotlib 3.10.9 e ipywidgets 8.1.9.

```
conda create -n conduccion python=3.10 numpy pandas matplotlib ipywidgets jupyterlab
conda activate conduccion
jupyter lab PalaciosReydi_diseñoconduccion.ipynb
```

El notebook debe abrirse desde esta carpeta, porque lee los datos de `datos/` con una ruta relativa. La interfaz aparece al ejecutar todas las celdas.
