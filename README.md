# Spain Real Estate Dashboard

## 1. Descripción del proyecto

Este proyecto consiste en desarrollar un dashboard interactivo para analizar los precios de la vivienda en España utilizando Python y Flask.

La aplicación permite consultar los datos inmobiliarios mediante diferentes filtros y visualizar estadísticas y gráficos para facilitar la comprensión de la evolución de los precios.

## 2. Fuente de los datos

Los datos utilizados en este proyecto proceden del conjunto de datos **"Valor tasado de la vivienda"**, publicado por el Ministerio de Vivienda y Agenda Urbana de España.

- **Portal de datos:** [Datos.gob.es](https://datos.gob.es/es/catalogo/e05233601-valor-tasado-de-la-vivienda)
- **Archivo CSV original:** https://cdn.mivau.gob.es/portal-web-mivau/Datos_MIVAU/CSV/VDP006_01.csv
- **Formato:** CSV
- **Separador:** Punto y coma (`;`)
- **Unidad de medida:** Euros por metro cuadrado (€/m²).

El conjunto de datos contiene las siguientes columnas:

- Año
- Trimestre
- Valor
- Régimen
- CPRO
- Provincia
- Comunidad_Autónoma
- CODAUTO

## 3. Tecnologías utilizadas

- **Python:** Lenguaje de programación principal.
- **Flask:** Framework utilizado para desarrollar la aplicación web.
- **Pandas:** Biblioteca