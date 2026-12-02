from datetime import date

from app.tasks.cron import lookback_date_from

START = date(2026, 12, 2)


def test_no_start_date_keeps_full_window():
    assert lookback_date_from(date(2026, 12, 3), 3, None) == date(2026, 12, 1)


def test_start_date_ramps_the_window_up_to_lookback():
    assert lookback_date_from(date(2026, 12, 2), 3, START) == date(2026, 12, 2)
    assert lookback_date_from(date(2026, 12, 3), 3, START) == date(2026, 12, 2)
    assert lookback_date_from(date(2026, 12, 4), 3, START) == date(2026, 12, 2)
    assert lookback_date_from(date(2026, 12, 5), 3, START) == date(2026, 12, 3)


def test_target_before_start_date_skips_the_fire():
    assert lookback_date_from(date(2026, 12, 1), 3, START) is None
