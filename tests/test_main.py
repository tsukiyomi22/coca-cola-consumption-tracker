import pytest
from coca_cola_tracker import CocaColaTracker, sqlite3

def test_init():
    tracker = CocaColaTracker("test.db")
    assert tracker.db_name == "test.db"
    assert not tracker.users

def test_register_user():
    tracker = CocaColaTracker("test.db")
    tracker.register_user()
    assert len(tracker.users) > 0
    for user in tracker.users:
        assert isinstance(user, dict)
        assert "username" in user and "password" in user

def test_login_valid_credentials():
    tracker = CocaColaTracker("test.db")
    tracker.register_user()
    assert tracker.login()

def test_login_invalid_username():
    tracker = CocaColaTracker("test.db")
    with pytest.raises(ValueError):
        tracker.login()

def test_login_invalid_password():
    tracker = CocaColaTracker("test.db")
    tracker.register_user()
    with pytest.raises(ValueError):
        tracker.login(username="invalid", password="")

def test_log_entry_valid_input():
    tracker = CocaColaTracker("test.db")
    tracker.register_user()
    tracker.log_entry()
    assert sqlite3.connect(tracker.db_name).cursor().execute("SELECT * FROM log_entries").fetchone() is not None

def test_log_entry_invalid_date_format():
    tracker = CocaColaTracker("test.db")
    with pytest.raises(sqlite3.Error):
        tracker.log_entry(date="invalid", time="", quantity=1, type_="Coke")

def test_get_summary_empty_database():
    tracker = CocaColaTracker("test.db")
    assert tracker.get_summary() == {}

def test_get_summary_valid_data():
    tracker = CocaColaTracker("test.db")
    tracker.register_user()
    tracker.log_entry(date="2022-01-01", time="", quantity=1, type_="Coke")
    tracker.log_entry(date="2022-01-02", time="", quantity=2, type_="Diet Coke")
    summary = tracker.get_summary()
    assert len(summary) > 0
    for date, quantity in summary.items():
        assert isinstance(quantity, int)

def test_get_summary_invalid_query():
    tracker = CocaColaTracker("test.db")
    with pytest.raises(sqlite3.Error):
        tracker.get_summary()

def test_main_valid_input():
    tracker = CocaColaTracker("test.db")
    tracker.register_user()
    tracker.login()
    assert not tracker.main().exit

def test_main_invalid_username():
    tracker = CocaColaTracker("test.db")
    with pytest.raises(ValueError):
        tracker.main(username="invalid", password="")

def test_main_invalid_password():
    tracker = CocaColaTracker("test.db")
    tracker.register_user()
    with pytest.raises(ValueError):
        tracker.main(username="valid", password="invalid")

def test_main_invalid_choice():
    tracker = CocaColaTracker("test.db")
    tracker.register_user()
    tracker.login()
    assert not tracker.main().exit