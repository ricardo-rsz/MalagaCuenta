# MALAGACUENTA — Catálogo de fuentes de datos

## 1. Fuentes de datos

- **Proveedor:** Ayuntamiento de Málaga.
- **Portal:** https://datosabiertos.malaga.eu/
- **Plataforma:** CKAN.
- **Formatos:** CSV, XLSX, ODS y PDF.
- **Licencia:** Creative Commons Attribution 4.0 International (CC BY 4.0).

## 2. Presupuestos municipales (2025–2026)

Se utilizarán los presupuestos municipales de ambos ejercicios en formato CSV.

| Año | Recurso ID | Archivo | URL |
|---|---|---|---|
| 2025 | `fbddc0ab-9cf7-4b1d-9a44-da8bc90e7a5d` | `definitivo.csv` | [Presupuesto 2025](https://datosabiertos.malaga.eu/recursos/presidencia/presupuestos2025/definitivo.csv) |
| 2026 | `ee6b3124-3429-488e-b923-74bee6d821c2` | `definitivo.csv` | [Presupuesto 2026](https://datosabiertos.malaga.eu/recursos/presidencia/presupuestos2026/definitivo.csv) |

**Campos principales:**

| Campo | Descripción |
|---|---|
| `TIPO` | Gasto (G) o ingreso (I). |
| `ENTIDAD` | Código de entidad municipal. |
| `EJERCICIO` | Año presupuestario. |
| `ORGÁNICO` | Código de unidad organizativa. |
| `PROGRAMA` | Código de programa presupuestario. |
| `ECONÓMICO` | Código de clasificación económica. |
| `IMPORTE` | Importe presupuestario. |

### Clasificaciones presupuestarias

Los códigos del presupuesto se completarán mediante cuatro ficheros auxiliares. Cada ejercicio utilizará sus propias clasificaciones.

| Clasificación | Archivo | Recurso ID 2025 | Recurso ID 2026 |
|---|---|---|---|
| Entidades | `entidades.csv` | `58aeceeb-9a04-44c5-ae8d-4cd6af12cf0e` | `81ba7aa6-e2ef-4678-a607-0bbbbbc2f3de` |
| Estructura orgánica | `organicosporentidad.csv` | `7733b5b5-bb68-46c3-bb5e-4c2f6d37e896` | `7c6ed1c7-8302-42f8-accd-00c0a4978e0a` |
| Programas | `programas.csv` | `768b75c6-0258-4c27-9687-590e258e6c4c` | `295617b5-60e2-4348-8e52-eef7a27995a8` |
| Clasificación económica | `economicos.csv` | `bf615d4d-9958-4abf-b07a-6dc3fcfc604b` | `4573cc0e-aebe-4c7b-9d77-aef52588a168` |

Los ficheros están disponibles en las siguientes rutas:

- **2025:** https://datosabiertos.malaga.eu/recursos/presidencia/presupuestos2025/
- **2026:** https://datosabiertos.malaga.eu/recursos/presidencia/presupuestos2026/

Estas clasificaciones permiten identificar las entidades municipales, sus unidades organizativas, los programas presupuestarios y la naturaleza económica de ingresos y gastos.

### Presupuesto consolidado 2026

Se utilizará como fuente complementaria para analizar el presupuesto consolidado municipal.

- **Dataset:** Presupuestos estado consolidado 2026.
- **Formato:** CSV.
- **Recurso ID:** `d50a576f-00c8-4593-857b-be5f8e534b93`.
- **Fuente:** https://datosabiertos.malaga.eu/dataset/presupuestos-estado-consolidado-2026

## 3. Contratación pública (2026)

Se incorporarán los datos de contratación del Ayuntamiento de Málaga correspondientes a los tres primeros trimestres de 2026. Se priorizará el formato XLSX frente a ODS y PDF.

| Dataset | Último periodo seleccionado | Fuente |
|---|---|---|
| Contratos formalizados | T3 2026 | [Contratos formalizados](https://datosabiertos.malaga.eu/dataset/contratos-formalizados-3-trimestre-2026-ayuntamiento-de-malaga) |
| Contratos menores | T3 2026 | [Contratos menores](https://datosabiertos.malaga.eu/dataset/contratos-menores-3er-trimestre-2026-ayuntamiento-de-malaga) |

Los datos permitirán analizar proveedores, importes de licitación y adjudicación, procedimientos de contratación y evolución trimestral de la actividad contractual.

## 4. Tratamiento y validación de datos

Los presupuestos de 2025 y 2026 deberán relacionarse con sus respectivas tablas de clasificación mediante los códigos `ENTIDAD`, `ORGÁNICO`, `PROGRAMA` y `ECONÓMICO`. Se comprobará la cobertura de las clasificaciones, especialmente la orgánica para cada entidad.

Los datos de contratación permanecerán separados de los presupuestarios hasta identificar relaciones fiables entre ambos conjuntos.

Antes de integrar las fuentes se revisarán la estructura de columnas, los tipos de datos, los valores nulos, los duplicados, los formatos numéricos y de fechas, la codificación de los archivos, la cobertura histórica y la consistencia de los códigos.

## 5. Atribución y licencia

La fuente de todos los conjuntos de datos es el **Ayuntamiento de Málaga**, a través de su portal de datos abiertos:

https://datosabiertos.malaga.eu/

La licencia aplicable es **Creative Commons Attribution 4.0 International (CC BY 4.0)**. La aplicación y su documentación deberán incluir la atribución correspondiente al proveedor de los datos.