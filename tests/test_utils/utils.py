import logging

import utils
import pandas as pd

logger = logging.getLogger("test_utils_logger")
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s| %(name)s | %(message)s",
)


def get_performance_report_pandas(*filenames: str) -> pd.DataFrame:
    dfs = []

    for filename in filenames:
        try:
            df = pd.read_csv(filename, encoding="utf-8")
            dfs.append(df)
        except FileNotFoundError:
            logger.error(
                f"Filename {filename} doesn't exists. Skipped in report calculation."
            )

    if not dfs:
        return pd.DataFrame(columns=["position", "performance"])

    df = pd.concat(dfs, ignore_index=True)

    grouped = (
        df.groupby("position")["performance"]
        .agg(total_performance="sum", count="count", avg="mean")
        .reset_index()
    )

    grouped = grouped.sort_values("avg", ascending=False)

    report_df = grouped[["position", "avg"]].rename(columns={"avg": "performance"})
    report_df = report_df.reset_index(drop=True)

    return report_df


def convert_performance_report_to_df(report: utils.PerformanceReport) -> pd.DataFrame:
    data = [
        {"position": position, "performance": performance_info["avg"]}
        for position, performance_info in report.items()
    ]
    return pd.DataFrame.from_dict(data)
