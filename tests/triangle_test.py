from src.triangle import Triangle
import pytest

@pytest.mark.parametrize("type_of_number", ["integer", "float"], id=["asd"])

def test_rectangle_area_positive(api_server, type_of_number):
    side_a, side_b, side_c, area = api_server(type_of_number=type_of_number)
    print(side_c, side_a,side_b, area)
    t = Triangle(side_a, side_b, side_c)
    assert t.area == area


@pytest.mark.parametrize(("side_a", "side_b", "side_c"), [
    (0, 5, 5),
    (-1, 5, 6),
    (1, 2, 10)],
    ids=["zero_value", "negative_value", "invalid_triangle_inequality"])

def test_triangle_negative(side_a, side_b, side_c):
    with pytest.raises(ValueError):
        Triangle(side_a, side_b, side_c)


@pytest.mark.parametrize(("side_a", "side_b", "side_c", "expected_perimetr"),
[
    (3, 4, 5, 12),
    (5, 5, 6, 16),
    (5, 5, 5, 15),
    (6, 8, 10, 24)
],
ids=["right_triangle", "isosceles_triangle", "equilateral_triangle", "right_triangle_6_8_10"]

                         )
def test_triangle_perimetr(side_a, side_b, side_c, expected_perimetr):
    t = Triangle(side_a, side_b, side_c)
    assert t.perimeter == expected_perimetr


