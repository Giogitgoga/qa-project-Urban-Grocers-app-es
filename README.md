## 🛒 Acerca de la aplicación: Urban Grocers

**Urban Grocers** es una aplicación web y de servicios backend orientada al comercio electrónico y la entrega de productos de supermercado / víveres a domicilio.

Entre las funcionalidades clave del sistema se encuentran:
* **Catálogo y kits de productos:** Organización de artículos por categorías y creación o gestión de kits/combos para el usuario.
* **Carrito de compras y pedidos:** Incorporación de productos, cálculo o validación de cantidades y procesamiento de órdenes.
* **Comunicación cliente–servidor (API REST):** Intercambio de datos mediante peticiones HTTP (`GET`, `POST`, `PUT`, `DELETE`) con respuestas estructuradas (como **JSON** / **XML**)
  
# 🛒 QA Project: Urban Grocers (API Testing & Backend Validation)

Proyecto de aseguramiento de calidad enfocado en pruebas de API REST y validación de lógica de negocio en **Urban Grocers**, aplicación orientada a la gestión de kits de productos y carritos de compra.

## 🎯 Objetivos de Prueba
* Validar la creación, consulta, actualización y eliminación de recursos mediante endpoints HTTP (`POST`, `GET`, `PUT`, `DELETE`).
* Verificar códigos de estado (`200`, `201`, `400`, `404`, etc.) y la estructura de respuestas en **JSON** (y **XML/XSD** si aplica).
* Evaluar el comportamiento del servidor ante entradas inválidas, límites de datos y escenarios negativos.

## 🧪 Metodología y Herramientas
* **Pruebas de API:** Colecciones y peticiones en **Postman**.
* **Automatización de Pruebas API:** **Python**, **Pytest** y **`requests`** (si aplica en el repo).
* **Gestión de Defectos:** Reportes estructurados con evidencia de *request/response* en **Jira**.

## 📂 Estructura del Repositorio
* `docs/` — Documentación de pruebas de API, casos negativos y reportes de defectos.
* `postman/` — Colección de Postman y entorno (si los subes).
* `*.py` — Scripts de pruebas automatizadas de endpoints.

## ⚙️ Instalación y Ejecución
```bash
git clone [https://github.com/Giogitgoga/qa-project-Urban-Grocers-app-es.git](https://github.com/Giogitgoga/qa-project-Urban-Grocers-app-es.git)
cd qa-project-Urban-Grocers-app-es
pip install pytest requests
pytest -v
