import pytest
from src.circle import Circle


@pytest.mark.parametrize("type_of_number", ["integer", "float"], ids=["integer", "float"])
def test_circle_area_positive(api_server_circle, type_of_number):
    r, area = api_server_circle(type_of_number=type_of_number)
    print(r, area)
    c = Circle(r)
    assert c.area == pytest.approx(area)


@pytest.mark.parametrize("r", [
    0,
    -1],
    ids=["zero_value", "negative_value"])
def test_circle_negative(r):
    with pytest.raises(ValueError):
        Circle(r)


@pytest.mark.parametrize(("r", "expected_perimeter"),
    [
        (1, 6.283185307179586),
        (2, 12.566370614359172),
        (5, 31.41592653589793),
        (10, 62.83185307179586)
    ],
    ids=["radius_1", "radius_2", "radius_5", "radius_10"]
)
def test_circle_perimeter(r, expected_perimeter):
    c = Circle(r)
    assert c.perimeter == pytest.approx(expected_perimeter)