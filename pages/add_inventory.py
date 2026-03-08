from selenium.webdriver.common.by import By

class InventoryPage:

    add_cart_backpack_id = "add-to-cart-sauce-labs-backpack"
    remove_backpack_id = "remove-sauce-labs-backpack"
    cart_icon_class = "shopping_cart_link"
    cart_badge_class = "shopping_cart_badge"

    def __init__(self, driver):
        self.driver = driver

    def addBackpackToCart(self):
        self.driver.find_element(By.ID, self.add_cart_backpack_id).click()

    def removeBackpack(self):
        self.driver.find_element(By.ID, self.remove_backpack_id).click()

    def clickCart(self):
        self.driver.find_element(By.CLASS_NAME, self.cart_icon_class).click()

    def getCartCount(self):
        return self.driver.find_element(By.CLASS_NAME, self.cart_badge_class).text


