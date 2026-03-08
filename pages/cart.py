from selenium.webdriver.common.by import By

class CartPage:

    remove_button_id = "remove-sauce-labs-backpack"
    continue_shopping_id = "continue-shopping"
    checkout_button_id = "checkout"
    product_name_class = "inventory_item_name"

    def __init__(self, driver):
        self.driver = driver

    def clickRemove(self):
        self.driver.find_element(By.ID, self.remove_button_id).click()

    def clickContinueShopping(self):
        self.driver.find_element(By.ID, self.continue_shopping_id).click()

    def clickCheckout(self):
        self.driver.find_element(By.ID, self.checkout_button_id).click()

    def getProductName(self):
        return self.driver.find_element(By.CLASS_NAME, self.product_name_class).text