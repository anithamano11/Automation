import pytest


pytestmark = [pytest.mark.fe ,pytest.mark.slow]

@pytest.fixture
def my_setup(scope='module'):
    print("hi setup")
    return {'id':28 ,'name':'Aday'}


@pytest.mark.smoke
def test_login_page_valid_user(my_setup):
    print("Login with valid user")
print("Name:{}".format(my_setup.get('name')))

@pytest.mark.regression
def test_login_page_wrong_password():
    print("Login with wrong password")
test_login_page_wrong_password()
