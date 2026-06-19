from datetime import date, datetime, time

from pico_y_placa.license_plate import LicensePlate
from pico_y_placa.schedule import RestrictedTimeRange


class PicoYPlacaPredictor:
    """Predicts whether a car can be on the road under Pico y Placa rules."""

    DATE_FORMAT = "%Y-%m-%d"
    TIME_FORMAT = "%H:%M"

    RESTRICTED_DIGITS_BY_WEEKDAY = {
        0: (1, 2),
        1: (3, 4),
        2: (5, 6),
        3: (7, 8),
        4: (9, 0),
    }

    RESTRICTED_TIME_RANGES = (
        RestrictedTimeRange(time(7, 0), time(9, 30)),
        RestrictedTimeRange(time(16, 0), time(19, 30)),
    )

    def can_be_on_road(self, plate_number: str, date_text: str, time_text: str) -> bool:
        """Return True if the car can be on the road for the given inputs."""

        plate = LicensePlate(plate_number)
        target_date = self._parse_date(date_text)
        target_time = self._parse_time(time_text)

        restricted_day = self._is_restricted_day(plate, target_date)
        restricted_time = self._is_restricted_time(target_time)

        return not (restricted_day and restricted_time)

    def _parse_date(self, date_text: str) -> date:
        """Convert date text into a date object."""

        try:
            return datetime.strptime(date_text, self.DATE_FORMAT).date()
        except ValueError as error:
            raise ValueError("Date must use YYYY-MM-DD format.") from error

    def _parse_time(self, time_text: str) -> time:
        """Convert time text into a time object."""

        try:
            return datetime.strptime(time_text, self.TIME_FORMAT).time()
        except ValueError as error:
            raise ValueError("Time must use HH:MM format in 24-hour time.") from error

    def _is_restricted_day(self, plate: LicensePlate, target_date: date) -> bool:
        """Return True if the plate is restricted on the given date."""

        weekday = target_date.weekday()
        restricted_digits = self.RESTRICTED_DIGITS_BY_WEEKDAY.get(weekday, ())

        return plate.last_digit() in restricted_digits

    def _is_restricted_time(self, target_time: time) -> bool:
        """Return True if the time is inside any restricted time range."""

        for restricted_range in self.RESTRICTED_TIME_RANGES:
            if restricted_range.contains(target_time):
                return True

        return False