import sender_stand_request
import data


def get_new_user_token():
    """Crea un nuevo usuario y devuelve su authToken."""
    user_body = data.user_body.copy()
    response = sender_stand_request.post_new_user(user_body)
    return response.json()["authToken"]


def get_kit_body(name):
    """Copia el kit_body base y actualiza el campo name."""
    current_body = data.kit_body.copy()
    current_body["name"] = name
    return current_body


def positive_assert(kit_body):
    """Función de aserción para pruebas positivas (Código de respuesta 201)."""
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(kit_body, auth_token)

    assert response.status_code == 201
    assert response.json()["name"] == kit_body["name"]


def negative_assert_code_400(kit_body):
    """Función de aserción para pruebas negativas (Código de respuesta 400)."""
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(kit_body, auth_token)

    assert response.status_code == 400


# -------------------------------------------------------------------
# Pruebas automatizadas (1 a 9)
# -------------------------------------------------------------------

# Pruebas de número de caracteres
def test_create_kit_1_letter_in_name_get_success_response():
    """Prueba 1: El número permitido de caracteres (1)"""
    kit_body = get_kit_body("a")
    positive_assert(kit_body)


def test_create_kit_511_letters_in_name_get_success_response():
    """Prueba 2: El número permitido de caracteres (511)"""
    string_511 = ("Abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                  "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                  "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                  "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                  "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                  "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                  "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                  "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                  "abcdabcdabcdabcdabcdabcdabcdabC")
    kit_body = get_kit_body(string_511)
    positive_assert(kit_body)


def test_create_kit_empty_name_get_error_response():
    """Prueba 3: El número de caracteres es menor que la cantidad permitida (0)"""
    kit_body = get_kit_body("")
    negative_assert_code_400(kit_body)


def test_create_kit_512_letters_in_name_get_error_response():
    """Prueba 4: El número de caracteres es mayor que la cantidad permitida (512)"""
    string_512 = ("Abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                  "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                  "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                  "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                  "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                  "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                  "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                  "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                  "abcdabcdabcdabcdabcdabcdabcdabD")
    kit_body = get_kit_body(string_512)
    negative_assert_code_400(kit_body)


# Pruebas de tipos de caracteres permitidos
def test_create_kit_has_special_symbol_in_name_get_success_response():
    """Prueba 5: Se permiten caracteres especiales"""
    kit_body = get_kit_body("\"№%@\",")
    positive_assert(kit_body)


def test_create_kit_has_space_in_name_get_success_response():
    """Prueba 6: Se permiten espacios"""
    kit_body = get_kit_body(" A Aaa ")
    positive_assert(kit_body)


def test_create_kit_has_number_in_name_get_success_response():
    """Prueba 7: Se permiten números"""
    kit_body = get_kit_body("123")
    positive_assert(kit_body)


# Pruebas con parámetros no válidos
def test_create_kit_no_name_in_body_get_error_response():
    """Prueba 8: El parámetro 'name' no se pasa en la solicitud"""
    kit_body = {}
    negative_assert_code_400(kit_body)


def test_create_kit_has_number_type_in_name_get_error_response():
    """Prueba 9: Se ha pasado un tipo de parámetro diferente (número entero)"""
    kit_body = get_kit_body(123)
    negative_assert_code_400(kit_body)