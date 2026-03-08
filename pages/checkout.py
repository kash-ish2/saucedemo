from selenium.webdriver.common.by import By

class CheckoutInformationPage:

    textbox_firstname_id = "first-name"
    textbox_lastname_id = "last-name"
    textbox_postalcode_id = "postal-code"
    button_continue_id = "continue"
    error_message_xpath = "//h3[@data-test='error']"

    def __init__(self, driver):
        self.driver = driver

    def setFirstName(self, firstname):
        self.driver.find_element(By.ID, self.textbox_firstname_id).send_keys(firstname)

    def setLastName(self, lastname):
        self.driver.find_element(By.ID, self.textbox_lastname_id).send_keys(lastname)

    def setPostalCode(self, postal):
        self.driver.find_element(By.ID, self.textbox_postalcode_id).send_keys(postal)

    def clickContinue(self):
        self.driver.find_element(By.ID, self.button_continue_id).click()

    def getErrorMessage(self):
        return self.driver.find_element(By.XPATH, self.error_message_xpath).text