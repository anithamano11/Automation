
import pytest

pytestmark = [pytest.mark.fe ,pytest.mark.slow]
class TestCheckout(object):
    def test_checkout_as_guest(self):
        print("Checkout")

    def test_checkout_with_existing(self):
        print("class")