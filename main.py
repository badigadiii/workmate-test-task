import argparse
import utils


def main():
    parser = argparse.ArgumentParser(description="Обработка CSV файлов")
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Список входных CSV файлов через пробел",
    )
    parser.add_argument(
        "--report",
        required=False,
        help="Имя выходного файла для отчета без расширения файла",
    )

    args = parser.parse_args()

    performance_info = utils.get_performance_report(*args.files)
    utils.print_performance_report(performance_info)

    if args.report:
        utils.save_performance_report(args.report + ".csv", performance_info)


if __name__ == "__main__":
    main()
