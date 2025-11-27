import pandas as pd

import test_utils
import utils


def test_report_processing_with_two_files():
    filenames = ["tests/tests_input/employees1.csv", "tests/tests_input/employees2.csv"]

    report1 = utils.get_performance_report(*filenames)
    report1 = test_utils.convert_performance_report_to_df(report1)
    report2 = test_utils.get_performance_report_pandas(*filenames)

    report1 = report1.sort_values(["performance", "position"]).reset_index(drop=True)
    report2 = report2.sort_values(["performance", "position"]).reset_index(drop=True)

    pd.testing.assert_frame_equal(report1, report2, atol=1e-6)


def test_report_processing_with_one_file():
    filename = "tests/tests_input/employees1.csv"

    report1 = utils.get_performance_report(filename)
    report1 = test_utils.convert_performance_report_to_df(report1)
    report2 = test_utils.get_performance_report_pandas(filename)

    report1 = report1.sort_values(["performance", "position"]).reset_index(drop=True)
    report2 = report2.sort_values(["performance", "position"]).reset_index(drop=True)

    pd.testing.assert_frame_equal(report1, report2, atol=1e-6)


def test_report_processing_with_not_existed_files():
    filename = "tests/tests_input/not_real_file.csv"

    report1 = utils.get_performance_report(filename)
    report1 = test_utils.convert_performance_report_to_df(report1)
    report2 = test_utils.get_performance_report_pandas(filename)

    assert report1.empty == report2.empty
