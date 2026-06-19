from pico_y_placa.predictor import PicoYPlacaPredictor


def main() -> None:
    print("Pico y Placa Predictor")
    print("----------------------")

    plate_number = input("Enter the license plate number, for example PBX-1234: ")
    date_text = input("Enter the date in YYYY-MM-DD format, for example 2026-06-16: ")
    time_text = input("Enter the time in HH:MM format, for example 08:00: ")

    predictor = PicoYPlacaPredictor()

    try:
        can_drive = predictor.can_be_on_road(
            plate_number=plate_number,
            date_text=date_text,
            time_text=time_text,
        )

        if can_drive:
            print("Result: The car CAN be on the road.")
        else:
            print("Result: The car CANNOT be on the road.")

    except ValueError as error:
        print(f"Invalid input: {error}")


if __name__ == "__main__":
    main()