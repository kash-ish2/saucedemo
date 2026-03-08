import pytest
from pages.login import LoginPage
from pages.add_inventory import InventoryPage
from pages.cart import CartPage
from pages.checkout import CheckoutInformationPage


class TestCheckoutInformation:

    def test_firstname_required(self, setup):
        driver = setup
        driver.get("https://www.saucedemo.com/")

        # Login
        lp = LoginPage(driver)
        lp.setUsername("standard_user")
        lp.setPassword("secret_sauce")
        lp.clickLogin()

        # Inventory
        ip = InventoryPage(driver)
        ip.addBackpackToCart()
        ip.clickCart()

        # Cart
        cp = CartPage(driver)
        cp.clickCheckout()

        # Checkout form
        cip = CheckoutInformationPage(driver)
        cip.clickContinue()