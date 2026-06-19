class LicensePlate:
    """Represents a license plate with the format ABC-1234."""

    EXPECTED_LENGTH = 8
    LETTER_COUNT = 3
    DIGIT_COUNT = 4
    SEPARATOR = "-"

    def __init__(self, value: str) -> None:
        self.value = value.strip().upper()
        self._validate_format()

    def last_digit(self) -> int:
        """Return the last digit of the license plate."""

        return int(self.value[-1])

    def _validate_format(self) -> None:
        """Validate that the license plate has the format ABC-1234."""

        if len(self.value) != self.EXPECTED_LENGTH:
            raise ValueError("License plate must have the format ABC-1234.")

        letters = self.value[: self.LETTER_COUNT]
        separator = self.value[self.LETTER_COUNT]
        digits = self.value[self.LETTER_COUNT + 1 :]

        if not letters.isalpha():
            raise ValueError("The first three characters must be letters.")

        if separator != self.SEPARATOR:
            raise ValueError("License plate must contain a hyphen after the first three letters.")

        if len(digits) != self.DIGIT_COUNT or not digits.isdigit():
            raise ValueError("The last four characters must be digits.")