# Panel del Mercado Inmobiliario en España

Aplicación web interactiva para explorar los precios de la vivienda en
España y analizar su evolución durante los últimos diez años.

**Aplicación publicada:** [Panel del Mercado Inmobiliario en
España](https://ahmediqelan.pythonanywhere.com/)

## Objetivo

El proyecto facilita el análisis del mercado inmobiliario español
mediante una interfaz visual e interactiva. Permite consultar datos por
provincia, año y tipo de vivienda, y observar los resultados mediante
indicadores, gráficos, una tabla histórica y un mapa.

## Funcionalidades principales

-   Selección de provincia, año y tipo de vivienda mediante un
    formulario.
-   Selección de provincias haciendo clic directamente en el mapa.
-   Sincronización entre el formulario y el mapa: ambos permiten cambiar
    la provincia seleccionada.
-   Indicadores del precio máximo (*High*), precio medio (*Average*) y
    precio mínimo (*Low*).
-   Gráfico con la evolución anual del precio medio durante un periodo
    de diez años.
-   Tabla con los registros históricos disponibles.
-   Actualización dinámica mediante JavaScript y peticiones a Flask, sin
    recargar la página completa ni perder el contexto de navegación.

## Tecnologías utilizadas

  -----------------------------------------------------------------------
  Tecnología                          Función
  ----------------------------------- -----------------------------------
  Python                              Lenguaje principal del proyecto.

  Flask                               Aplicación web, rutas y gestión de
                                      solicitudes.

  Pandas                              Lectura, filtrado y procesamiento
                                      de los datos CSV.

  Matplotlib                          Generación del gráfico de evolución
                                      de precios.

  Plotly                              Creación del mapa interactivo y
                                      gestión de sus eventos.

  JavaScript                          Gestión de clics, eventos del
                                      formulario y actualización dinámica
                                      de la página.

  HTML                                Estructura de la interfaz mediante
                                      `index.html`.

  CSS                                 Estilos y presentación visual.

  GeoJSON                             Información geográfica para
                                      representar las provincias
                                      españolas.

  PythonAnywhere                      Alojamiento y publicación de la
                                      aplicación.
  -----------------------------------------------------------------------

## Fuente de los datos

Los datos inmobiliarios utilizados proceden de información publicada por
el **Ministerio de Vivienda y Agenda Urbana de España**. La información
se organiza en un archivo CSV que la aplicación lee y procesa para
realizar los cálculos y las visualizaciones.

Para representar las provincias se utiliza también un archivo geográfico
en formato **GeoJSON**.

**Nota sobre los datos:** los resultados dependen de la información
disponible en los archivos de origen. Cuando una provincia no dispone de
valores válidos, la aplicación no inventa ni estima precios.

## ¿Cómo funciona la interacción?

El usuario puede seleccionar una provincia de dos maneras:

1.  Desde el formulario, eligiendo los filtros y pulsando el botón
    «Buscar».
2.  Haciendo clic directamente sobre la provincia en el mapa.

Ambos métodos están conectados. Cuando cambia la provincia seleccionada,
JavaScript captura el evento y envía una petición a Flask. El servidor
aplica los filtros correspondientes y devuelve los datos necesarios para
actualizar los indicadores, el gráfico y la tabla.

Gracias a este mecanismo, las secciones del panel se actualizan sin
recargar toda la página. La interacción es más fluida y el usuario puede
explorar distintas provincias y filtros sin perder el contexto.

## Estructura del proyecto

``` text
proyecto/
│
├── app.py
├── data.py
├── charts.py
├── maps.py
├── inmombeleria.csv
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    ├── prices.png
    └── spain-provinces.geojson
```

### Descripción de los archivos

-   **`app.py`**: inicia Flask, define las rutas y coordina las
    peticiones del navegador con el procesamiento de datos y las
    visualizaciones.
-   **`data.py`**: carga el CSV y contiene las funciones para filtrar
    los registros y calcular las estadísticas.
-   **`charts.py`**: genera el gráfico de evolución de precios con
    Matplotlib.
-   **`maps.py`**: construye el mapa interactivo con Plotly y los datos
    geográficos.
-   **`inmombeleria.csv`**: contiene los datos inmobiliarios utilizados
    por la aplicación.
-   **`templates/index.html`**: plantilla HTML con la estructura del
    panel.
-   **`static/style.css`**: hoja de estilos de la interfaz.
-   **`static/prices.png`**: imagen del gráfico generado por la
    aplicación.
-   **`static/spain-provinces.geojson`**: geometrías de las provincias
    españolas utilizadas en el mapa.

## Instalación y ejecución local

### Requisitos

-   Python 3
-   pip

### 1. Crear un entorno virtual (recomendado)

``` bash
python -m venv venv
```

Activación en Windows (PowerShell):

``` powershell
.\venv\Scripts\Activate.ps1
```

Activación en macOS o Linux:

``` bash
source venv/bin/activate
```

### 2. Instalar las dependencias

``` bash
pip install flask pandas matplotlib plotly
```

### 3. Ejecutar la aplicación

``` bash
python app.py
```

Abre en el navegador la dirección local indicada por Flask, normalmente
`http://127.0.0.1:5000/`.

## Publicación

La aplicación está desplegada en **PythonAnywhere** y disponible
públicamente:

**<https://ahmediqelan.pythonanywhere.com/>**

## Conclusión

El proyecto integra procesamiento de datos, visualización estadística,
cartografía interactiva y desarrollo web. Su característica principal es
la conexión entre el formulario y el mapa: el usuario puede explorar las
provincias desde cualquiera de los dos medios y consultar cómo cambian
los indicadores, el gráfico y la tabla de forma dinámica, sin recargar
la página completa.

El resultado es un panel web para el análisis exploratorio del mercado
inmobiliario español y la evolución de sus precios durante los últimos
diez años.
