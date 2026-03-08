import pytest
from pages.login import LoginPage
from pages.add_inventory import InventoryPage
from pages.cart import CartPage

class Test_Cart:

    def test_verify_product_in_cart(self, setup):

        driver = setup
        driver.get("https://www.saucedemo.com/")

        # Login
        lp = LoginPage(driver)
        lp.setUsername("standard_user")
        lp.setPassword("secret_sauce")
        lp.clickLogin()

        # Add product from inventory
        ip = InventoryPage(driver)
        ip.addBackpackToCart()
        ip.clickCart()

        # Cart page
        cp = CartPage(driver)

        product = cp.getProductName()

        assert product == "Sauce Labs Backpack"

    def test_remove_product_from_cart(self, setup):

        driver = setup
        driver.get("https://www.saucedemo.com/")

        lp = LoginPage(driver)
        lp.setUsername("standard_user")
        lp.setPassword("secret_sauce")
        lp.clickLogin()

        ip = InventoryPage(driver)
        ip.addBackpackToCart()
        ip.clickCart()

        cp = CartPage(driver)

        cp.clickRemove()

        assert "Sauce Labs Backpack" not in driver.page_source

    def test_continue_shopping(self, setup):

        driver = setup
        driver.get("https://www.saucedemo.com/")

        lp = LoginPage(driver)
        lp.setUsername("standard_user")
        lp.setPassword("secret_sauce")
        lp.clickLogin()

        ip = InventoryPage(driver)
        ip.addBackpackToCart()
        ip.clickCart()

        cp = CartPage(driver)

        cp.clickContinueShopping()

        assert "inventory" in driver.current_url

    def test_checkout_navigation(self, setup):

        driver = setup
        driver.get("https://www.saucedemo.com/")

        lp = LoginPage(driver)
        lp.setUsername("standard_user")
        lp.setPassword("secret_sauce")
        lp.clickLogin()

        ip = InventoryPage(driver)
        ip.addBackpackToCart()
        ip.clickCart()

        cp = CartPage(driver)

        cp.clickCheckout()

        assert "checkout-step-one" in driver.current_url