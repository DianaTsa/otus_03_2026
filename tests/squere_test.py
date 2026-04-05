from src.square import Square
import pytest

@pytest.mark.parametrize("type_of_number",
                         ["integer",
                          "float"],
                         ids=["integer", "float"])
def test_rectangle_area_positive(api_server_square, type_of_number):
    side_a, area = api_server_square(type_of_number=type_of_number)
    print(side_a, area)
    r = Square(side_a)
    assert r.area == area

@pytest.mark.parametrize(
    "side_a",
    [
        0,
        (-1)
    ],
    ids=["zero value", "negative value"]
)
def test_rectangle_negative(side_a):
    with pytest.raises(ValueError):
        Square(side_a)
