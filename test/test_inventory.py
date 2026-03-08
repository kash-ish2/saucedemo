import pytest
from pages.login import LoginPage
from pages.add_inventory import InventoryPage



class Test_Inventory:

        def test_add_product_and_verify_cart(self, setup):
            driver = setup
            driver.get("https://www.saucedemo.com/")

            # Login
            lp = LoginPage(driver)
            lp.setUsername("standard_user")
            lp.setPassword("secret_sauce")
            lp.clickLogin()

            # Inventory page object
            ip = InventoryPage(driver)

            # Add product to cart
            ip.addBackpackToCart()

            # Verify cart count
            cart_count = ip.getCartCount()
            assert cart_count == "1"

        def test_remove_product(self, setup):
            driver = setup
            driver.get("https://www.saucedemo.com/")

            # Login
            lp = LoginPage(driver)
            lp.setUsername("standard_user")
            lp.setPassword("secret_sauce")
            lp.clickLogin()

            ip = InventoryPage(driver)

            # Add product
            ip.addBackpackToCart()

            # Remove product
            ip.removeBackpack()

            # Verify cart badge removed
            assert "shopping_cart_badge" not in driver.page_source

        def test_open_cart(self, setup):
            driver = setup
            driver.get("https://www.saucedemo.com/")

            # Login
            lp = LoginPage(driver)
            lp.setUsername("standard_user")
            lp.setPassword("secret_sauce")
            lp.clickLogin()

            ip = InventoryPage(driver)

            # Add product
            ip.addBackpackToCart()

            # Click cart
            ip.clickCart()

            # Verify cart page
            assert "cart" in driver.current_url