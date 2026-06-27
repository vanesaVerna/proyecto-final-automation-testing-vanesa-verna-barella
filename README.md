# Automatización de Pruebas con Python
## Propósito del Proyecto

Este proyecto tiene como objetivo la automatización de pruebas funcionales sobre una aplicación web y servicios de API utilizando Python.

A través de pruebas automatizadas se busca validar funcionalidades críticas, mejorar la calidad del software y reducir la ejecución manual de casos de prueba, permitiendo una detección temprana de errores.

El framework está diseñado bajo buenas prácticas de automatización, incluyendo el patrón Page Object Model (POM), reutilización de código, separación de capas y generación de reportes HTML.

---
## Tecnologías Utilizadas
Lenguaje: Python 3.14+
Framework de testing: Pytest
Automatizacion UI: Selenium WebDriver
Pruebas de API: Requests y Response
Reportes HTML: pytest-html
Control de versiones:  Git / GitHub

---
## Ejecución de Pruebas
Ejecutar las pruebas con:
    pytest -v
    
---
## Estructura del Proyecto
PROYECTO-FINAL-AUTOMATION-TESTING
├── pages/              # Clases de POM (Page Object Model)
│   ├── base_page.py        # Métodos genéricos de Selenium
│   ├── login_page.py       # Selectores y flujos del Login
│   └── inventory_page.py   # Selectores y flujos de la Tienda
├── tests/              # Suites de prueba
│   ├── conftest.py         # Configuración del WebDriver y Hooks de captura
│   ├── test_api/           # Pruebas de Backend (GET, POST, DELETE)
│   └── test_ui/            # Pruebas de Frontend (SauceDemo)
├── pytest.ini          # Configuraciones de entorno y rutas de Pytest
└── requirements.txt    # Dependencias del proyecto
