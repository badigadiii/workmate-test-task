import csv
from typing import OrderedDict, TypedDict
import logging

from tabulate import tabulate

logger = logging.getLogger("utils_logger")
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s| %(name)s | %(message)s",
)


class PerformanceInfo(TypedDict):
    total_performance: float
    count: int
    avg: float | None


PerformanceReport = dict[str, PerformanceInfo] | OrderedDict[str, PerformanceInfo]


def order_data(
    performance_info: PerformanceReport,
) -> PerformanceReport:
    data = list(performance_info.items())
    ordered_data = sorted(data, key=lambda item: item[1]["avg"], reverse=True)
    return OrderedDict(ordered_data)


def get_performance_report(*filenames: str) -> PerformanceReport:
    performance_info: dict[str, PerformanceInfo] = {}

    for filename in filenames:
        try:
            with open(filename, "r", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    position = row["position"]
                    perf = float(row["performance"])

                    if position not in performance_info:
                        performance_info[position] = PerformanceInfo(
                            total_performance=perf,
                            count=1,
                            avg=None,
                        )
                    else:
                        info = performance_info[position]
                        info["total_performance"] += perf
                        info["count"] += 1
        except FileNotFoundError:
            logger.error(
                f"Filename {filename} doesn't exists. Skipped in report calculation."
            )

    for info in performance_info.values():
        info["avg"] = info["total_performance"] / info["count"]

    return order_data(performance_info)


def save_performance_report(
    output_filename: str, performance_info: PerformanceReport
) -> None:
    with open(output_filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["position", "performance"])

        for key, value in performance_info.items():
            writer.writerow([key, f"{value['avg']:.2f}"])


def print_performance_report(performance_info: PerformanceReport):
    data = [[key, value["avg"]] for key, value in performance_info.items()]
    headers = ["position", "performance"]
    print(tabulate(data, headers=headers, showindex="always", floatfmt=".2f"))


if __name__ == "__main__":
    r = get_performance_report("employees1.csv", "employees2.csv")
    print_performance_report(r)
