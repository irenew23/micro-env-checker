from env_checker.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_ecaa73():
    raw = [" orbit ", "quartz\n", "  ", "alpha"]
    assert process_data(raw) == ["orbit", "quartz", "alpha"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
