from app.auth import login

def test_login_success():
    assert login("admin", "admin123") == True

def test_login_fail():
    assert login("user", "123") == False