from argparse import ArgumentParser

from .generator.batch import run_batch


def main() -> None:
    parser = ArgumentParser(description="Генератор заказов такси")
    parser.add_argument(
        "--live",
        action="store_true",
        help="Продолжать создавать свежие заказы",
    )
    args = parser.parse_args()

    try:
        run_batch(live=args.live)
    except KeyboardInterrupt:
        print("\nГенератор остановлен.")