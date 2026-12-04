# Datos del proyecto: diseño de una línea de conducción a presión

Esta carpeta contiene los catálogos y parámetros que lee el programa. Cada valor indica su fuente con las claves descritas en `REFERENCIAS.md`.

## Formato común

- CSV separado por comas, codificación UTF-8 con BOM.
- Punto decimal, sin separador de miles. Una celda vacía se lee como `NaN`: dato inexistente o sin límite.
- Los nombres de columna, las claves y los códigos (`material`, `serie`, `escenario`, `clave`, `criterio`, `unidad`) van sin acentos ni símbolos. La unidad va al final del nombre de la columna: `_mm`, `_kgcm2`, `_mca`, `_MXN_m`, `_C`.
- Los textos descriptivos (`accesorio`, `ubicacion`, `descripcion`, `concepto`) sí llevan acentos.
- Los códigos de escenario son `agua_potable` y `riego`; `ambos` indica que el renglón aplica a los dos.

## Alcance de los datos

**Materiales.** PVC hidráulico y polietileno de alta densidad (PEAD PE4710). Son los materiales que tienen, en las fuentes consultadas, todos los datos del cálculo: dimensiones, presión de trabajo, rugosidad, factores por temperatura y precio.
- El hierro dúctil se excluye porque las fuentes no dan la rugosidad del revestimiento de mortero ni su espesor, y sin ellos no se conoce el diámetro interior.
- El acero se excluye porque sus catálogos no dan presión de trabajo para conducción de agua.

**Una sola serie de PVC por diámetro.** Las series inglesa (RD) y métrica (clase) se traslapan en diámetro y tienen presiones casi iguales: RD 41 = 6.9 y clase 7 = 7.0 kg/cm²; RD 21 = 13.7 y clase 14 = 14.0 kg/cm². Para no duplicar opciones:
- se usa la serie inglesa hasta DN 200 mm (8") y la métrica desde DN 250 mm;
- el corte coincide con el catálogo de precios de CONAGUA 2026, que cotiza la serie inglesa hasta 8" y la métrica desde 355 mm;
- las dimensiones son las del manual Durman (2007), que coinciden con las de los catálogos Cresco y Wavin para riego.

**PEAD.** Se incluyen las RD con presión de trabajo de al menos 5 kg/cm², la clase mínima del PVC: RD 26, 21, 17, 13.5, 11 y 9. Así los dos materiales se comparan en el mismo intervalo de presiones.

**Precios.** Una sola base: el catálogo general de precios unitarios de CONAGUA 2026, precio de lista, sin IVA declarado. Una tubería sin precio en ese catálogo se evalúa en lo hidráulico, pero no entra en la comparación económica.

**Temperatura.** Las propiedades del agua van de 0.1 a 40 °C. La presión de trabajo se corrige por temperatura hasta 60 °C, la temperatura máxima de servicio de ambos materiales.

## Archivos

| Archivo | Renglones | Contenido |
|---|---|---|
| `tuberias.csv` | 137 | Catálogo de tuberías con dimensiones, presión de trabajo y precio |
| `materiales.csv` | 2 | Rugosidad, coeficientes C y n, módulo de elasticidad y temperaturas |
| `factores_temperatura.csv` | 15 | Reducción de la presión de trabajo por temperatura |
| `propiedades_agua.csv` | 41 | Densidad y viscosidad del agua de 0.1 a 40 °C |
| `accesorios.csv` | 16 | Coeficiente K y juego mínimo de accesorios por escenario |
| `precios_accesorios.csv` | 36 | Precio por pieza de las válvulas, por diámetro |
| `criterios.csv` | 4 | Límites de velocidad y de presión |
| `parametros.csv` | 5 | Constantes del cálculo |
| `motores_comerciales.csv` | 25 | Potencias comerciales de motor y eficiencia mínima |
| `tarifas_cfe.csv` | 5 | Precio de la energía para riego y agua potable |

### `tuberias.csv`

| Columna | Unidad | Descripción |
|---|---|---|
| material | — | `PVC` o `PEAD` |
| serie | — | `inglesa` o `metrica` (PVC); `IPS` (PEAD PE4710) |
| clase | — | Etiqueta comercial: `RD 41`, `Clase 7`, etc. |
| DN_mm | mm | Diámetro nominal |
| DN_pulg | pulg | Diámetro nominal en pulgadas; vacío en la serie métrica |
| D_ext_mm | mm | Diámetro exterior |
| espesor_mm | mm | Espesor de pared: medio en PVC, mínimo en PEAD |
| D_int_mm | mm | Diámetro interior para el cálculo hidráulico |
| presion_trabajo_kgcm2 | kg/cm² | Presión de trabajo a 23 °C |
| presion_trabajo_mca | m | La misma presión en metros de columna de agua (×10) |
| precio_MXN_m | MXN/m | Precio de lista; vacío si no hay precio |
| fuente_catalogo, fuente_precio | — | Fuente de las dimensiones y de la presión; fuente y clave del precio |

- En PVC, `D_int_mm` es el diámetro interior medio publicado por Durman.
- En PEAD se calcula como D_ext − 2.12·e_min. Es el diámetro interior medio que usa el PPI: el espesor medio se toma como 1.06 veces el mínimo.

### `materiales.csv`

| Columna | Unidad | Descripción |
|---|---|---|
| eps_mm | mm | Rugosidad absoluta ε (Darcy-Weisbach) |
| C_hw | — | Coeficiente de Hazen-Williams |
| n_manning | — | Coeficiente de Manning |
| E_GPa | GPa | Módulo de elasticidad del material (golpe de ariete) |
| temp_base_C | °C | Temperatura a la que se da la presión de trabajo del catálogo |
| temp_max_C | °C | Temperatura máxima de servicio |

Del intervalo de E que da MAPAS se toma el límite superior. Un material más rígido da mayor celeridad y mayor sobrepresión, que es el caso conservador.

### `factores_temperatura.csv`

Columnas: `material`, `temp_hasta_C` (°C), `factor` (adimensional), `fuente`.

La presión de trabajo corregida es la del catálogo multiplicada por el factor. Se toma el primer renglón del material cuya `temp_hasta_C` sea mayor o igual que la temperatura del agua.

### `propiedades_agua.csv`

Columnas: `temp_C` (°C), `densidad_kg_m3` (kg/m³), `viscosidad_dinamica_Pa_s` (Pa·s), `viscosidad_cinematica_m2_s` (m²/s), `fuente`.

Entre renglones se interpola linealmente con `numpy.interp`.

### `accesorios.csv`

| Columna | Descripción |
|---|---|
| clave | Código del accesorio; enlaza con `precios_accesorios.csv` |
| accesorio | Nombre |
| K | Coeficiente de pérdida local: hm = K·V²/2g |
| en_linea | `True` si la pieza está en la línea y suma pérdida; `False` si va en derivación |
| min_agua_potable, min_riego | Cantidad mínima en cada escenario; 0 si no es obligatoria |
| ubicacion | Dónde se instala |
| fuente_K, fuente_minimo | Fuentes |

- Las válvulas de aire, desagüe y alivio van en derivación: no suman pérdida, pero sí costo.
- En agua potable, el número de válvulas de aire es el mayor entre el mínimo y L/1000, redondeado hacia arriba. La separación está en `parametros.csv`.
- Los codos y tes dependen del trazo y no tienen un mínimo de norma.

### `precios_accesorios.csv`

Columnas: `clave_accesorio`, `DN_mm`, `precio_MXN_pieza` (MXN), `descripcion`, `alcance`, `fuente`.

- Cubre DN 50 a 300 mm (aire: 25 a 200 mm).
- Criterio del proyecto: cada válvula se cotiza al DN de la tubería o al inmediato superior. Si la tubería es mayor que el DN máximo disponible, se toma el precio del mayor DN y el resultado lo indica con un aviso.
- La válvula de desagüe se cotiza como válvula de compuerta.

### `criterios.csv`

Columnas: `escenario`, `criterio`, `valor_min`, `valor_max`, `unidad`, `tipo`, `fuente`.

| criterio | Significado |
|---|---|
| velocidad | Velocidad media del flujo, V = Q/A |
| presion_relativa | Presión máxima de operación entre la presión de trabajo corregida por temperatura |

- Un criterio `obligatorio` descarta la opción que no lo cumple; uno `recomendado` solo genera una advertencia.
- Los límites son los mismos para PVC y PEAD.

### `parametros.csv`

Columnas: `parametro`, `valor`, `unidad`, `descripcion`, `fuente`.

Contiene la gravedad, la eficiencia de referencia del conjunto motor-bomba, la separación entre válvulas de aire, la celeridad de la onda en el agua y el módulo de elasticidad del agua. Se lee como diccionario con `dict(zip(df.parametro, df.valor))`.

### `motores_comerciales.csv`

Columnas: `potencia_HP` (HP), `potencia_kW` (kW = HP × 0.746), `eficiencia_min_pct` (%), `fuente`.

Motores trifásicos cerrados de 4 polos. Se usa para pasar la potencia calculada al motor comercial inmediato superior.

### `tarifas_cfe.csv`

Columnas: `tarifa`, `escenario`, `concepto`, `precio_MXN_kWh` (MXN/kWh), `fuente`.

- Las tarifas 9-CU y 9-N (riego) son de estímulo y aplican dentro de la cuota energética asignada.
- Las tarifas GDMTO y PDBT (agua potable) corresponden a la división Bajío.
