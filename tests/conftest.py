import pytest
import math


@pytest.fixture(scope="function", autouse=True)
def db():
    print("\nStart DB")
    yield
    print("\nEnd DB")


@pytest.fixture
def api_server(request):
    print("\nStart API")

    def _wrapper(type_of_number: str):
        if type_of_number == "integer":
            return 3, 5, 15
        if type_of_number == "float":
            return 3.5, 5.5, 19.25
        return None

    yield _wrapper
    print("\nEnd API")


@pytest.fixture
def api_server_circle(request):
    print("\nStart API Circle")

    def _wrapper(type_of_number: str):
        if type_of_number == "integer":
            return 3, math.pi * 3 ** 2
        if type_of_number == "float":
            return 3.5, math.pi * 3.5 ** 2
        return None

    yield _wrapper
    print("\nEnd API Circle")

@pytest.fixture
def api_server_square(request):
    print("\nStart API Square")

    def _wrapper(type_of_number: str):
        if type_of_number == "integer":
            return 5, 25
        if type_of_number == "float":
            return 5.5, 30.25
        return None

    yield _wrapper
    print("\nEnd API Square")