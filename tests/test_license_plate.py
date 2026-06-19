import pytest

from pico_y_placa.license_plate import LicensePlate


def test_accepts_valid_plate() -> None:
    plate = LicensePlate("PBX-1234")

    assert plate.value == "PBX-1234"


def test_accepts_lowercase_and_spaces() -> None:
    plate = LicensePlate(" pbx-1234 ")

    assert plate.value == "PBX-1234"


def test_gets_last_digit() -> None:
    plate = LicensePlate("PBX-1234")

    assert plate.last_digit() == 4


def test_gets_last_digit_when_plate_ends_in_zero() -> None:
    plate = LicensePlate("ABC-1200")

    assert plate.last_digit() == 0


def test_rejects_plate_without_hyphen() -> None:
    with pytest.raises(ValueError):
        LicensePlate("PBX1234")


def test_rejects_plate_with_less_than_three_letters() -> None:
    with pytest.raises(ValueError):
        LicensePlate("PB-1234")


def test_rejects_plate_with_more_than_four_digits() -> None:
    with pytest.raises(ValueError):
        LicensePlate("PBX-12345")


def test_rejects_plate_with_numbers_in_letters_section() -> None:
    with pytest.raises(ValueError):
        LicensePlate("P1X-1234")


def test_rejects_plate_with_letters_in_digits_section() -> None:
    with pytest.raises(ValueError):
        LicensePlate("PBX-12A4")


def test_rejects_empty_plate() -> None:
    with pytest.raises(ValueError):
        LicensePlate("   ")