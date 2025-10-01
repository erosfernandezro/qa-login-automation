Este proyecto de automatización de pruebas QA está diseñado para validar el comportamiento del formulario de inicio de sesión en la página web de prueba https://the-internet.herokuapp.com/login. Utilizando el poder de Python, el framework de pruebas Pytest y la librería Selenium, este proyecto verifica con precisión diferentes escenarios de inicio de sesión, tanto exitosos como fallidos, para asegurar la robustez de la funcionalidad.

--Requisitos y Dependencias--
Para ejecutar este proyecto, necesitas tener Python instalado en tu sistema.

Las siguientes librerías son esenciales y se han listado en el archivo requirements.txt:

Selenium: La herramienta fundamental para la automatización del navegador.

Pytest: El framework de pruebas utilizado para escribir y ejecutar los test cases.

WebDriverManager: Gestiona automáticamente los webdrivers del navegador, eliminando la necesidad de una configuración manual.

Allure Report: Para generar informes de pruebas visuales, detallados e interactivos.

Para instalar todas las dependencias, simplemente ejecuta el siguiente comando en la terminal desde la raíz del proyecto: Bash pip install -r requirements.txt

--Estructura del Proyecto--
El proyecto sigue un patrón de diseño Page Object Model (POM) para una mejor organización, modularidad y reutilización del código. A continuación se detalla la estructura principal:

src/: Contiene el código fuente de los "Page Objects" (objetos de página) que representan las páginas web y sus elementos, además de cualquier archivo de configuración.

tests/: Almacena todos los scripts de prueba escritos con Pytest. Cada archivo .py en esta carpeta contiene los escenarios de prueba.

reports/: Carpeta donde se generan los informes de Allure después de la ejecución de las pruebas.

screenshots/: En esta carpeta se guardan las capturas de pantalla tomadas durante la ejecución de las pruebas, especialmente útiles en caso de fallos.

--Cómo Ejecutar las Pruebas--
Para ejecutar todas las pruebas, navega hasta la raíz del proyecto en tu terminal y utiliza uno de los siguientes comandos:

Bash pytest
O
Bash python -m pytest

--Características Adicionales--
Capturas de Pantalla: El proyecto está configurado para tomar y guardar automáticamente capturas de pantalla de la página web cuando una prueba falla, lo cual facilita la depuración y el análisis de los errores.

Agrupación de Pruebas: Se utilizan las marcas de Pytest (@pytest.mark) para agrupar y ejecutar pruebas específicas, permitiendo una mayor flexibilidad en la ejecución.