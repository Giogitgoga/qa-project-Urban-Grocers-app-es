# 📋 Documentación QA — Urban Grocers

## 1. Alcance de Pruebas de API
Auditoría de los endpoints REST para creación de usuarios (`POST /api/v1/users`) y creación de kits personales (`POST /api/v1/kits`) mediante **Python**, **Pytest** y **`requests`**.

## 2. Matriz de Casos de Prueba (`create_kit_name_kit_test.py`)
| ID | Escenario de Prueba (Parámetro `name`) | Tipo de Prueba | Código HTTP Esperado |
| :--- | :--- | :--- | :---: |
| TC-01 | 1 carácter permitido (`"a"`) | Valor límite inferior válido | `201` |
| TC-02 | 511 caracteres permitidos | Valor límite superior válido | `201` |
| TC-03 | 0 caracteres (cadena vacía `""`) | Negativa / Límite inferior inválido | `400` |
| TC-04 | 512 caracteres (excede el máximo) | Negativa / Límite superior inválido | `400` |
| TC-05 | Caracteres especiales (`"№%@,"`) | Clase de equivalencia válida | `201` |
| TC-06 | Espacios permitidos (`" A Aaa "`) | Clase de equivalencia válida | `201` |
| TC-07 | Números como cadena (`"123"`) | Clase de equivalencia válida | `201` |
| TC-08 | Parámetro `name` no enviado (`{}`) | Negativa / Campo obligatorio faltante | `400` |
| TC-09 | Tipo de dato incorrecto (número `123` sin comillas) | Negativa / Tipo inválido | `400` |

## 3. Gestión de Defectos (Jira)
Las discrepancias detectadas en el manejo de errores (`500` en lugar de `400` ante parámetros faltantes o tipos de datos inválidos) se documentaron en **Jira** con el payload enviado, respuesta recibida y severidad correspondiente.