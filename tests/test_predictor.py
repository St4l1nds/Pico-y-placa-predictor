import pytest

from pico_y_placa.predictor import PicoYPlacaPredictor


def test_car_cannot_be_on_road_when_day_and_time_are_restricted() -> None:
    predictor = PicoYPlacaPredictor()

    result = predictor.can_be_on_road("PBX-1234", "2026-06-16", "08:00")

    assert result is False


def test_car_can_be_on_road_when_time_is_not_restricted() -> None:
    predictor = PicoYPlacaPredictor()

    result = predictor.can_be_on_road("PBX-1234", "2026-06-16", "10:00")

    assert result is True


def test_car_can_be_on_road_when_day_is_not_restricted_for_plate() -> None:
    predictor = PicoYPlacaPredictor()

    result = predictor.can_be_on_road("PBX-1234", "2026-06-15", "08:00")

    assert result is True


def test_plate_ending_in_zero_is_restricted_on_friday() -> None:
    predictor = PicoYPlacaPredictor()

    result = predictor.can_be_on_road("ABC-1200", "2026-06-19", "18:00")

    assert result is False


def test_weekend_has_no_restriction() -> None:
    predictor = PicoYPlacaPredictor()

    result = predictor.can_be_on_road("PBX-1234", "2026-06-20", "08:00")

    assert result is True


@pytest.mark.parametrize("restricted_time", ["07:00", "09:30", "16:00", "19:30"])
def test_boundary_times_are_restricted(restricted_time: str) -> None:
    predictor = PicoYPlacaPredictor()

    result = predictor.can_be_on_road("PBX-1234", "2026-06-16", restricted_time)

    assert result is False


@pytest.mark.parametrize("allowed_time", ["06:59", "09:31", "15:59", "19:31"])
def test_times_outside_restricted_ranges_are_allowed(allowed_time: str) -> None:
    predictor = PicoYPlacaPredictor()

    result = predictor.can_be_on_road("PBX-1234", "2026-06-16", allowed_time)

    assert result is True


def test_invalid_plate_format_raises_error() -> None:
    predictor = PicoYPlacaPredictor()

    with pytest.raises(ValueError):
        predictor.can_be_on_road("PBX1234", "2026-06-16", "08:00")


def test_invalid_date_format_raises_error() -> None:
    predictor = PicoYPlacaPredictor()

    with pytest.raises(ValueError):
        predictor.can_be_on_road("PBX-1234", "16-06-2026", "08:00")


def test_invalid_time_format_raises_error() -> None:
    predictor = PicoYPlacaPredictor()

    with pytest.raises(ValueError):
        predictor.can_be_on_road("PBX-1234", "2026-06-16", "8 PM")