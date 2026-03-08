import pytest
from pages.login import LoginPage


class Test_001_Login:

    baseURL = "https://www.saucedemo.com/"
    username = "standard_user"
    password = "secret_sauce"

    def test_login(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        lp = LoginPage(self.driver)

        lp.setUsername(self.username)
        lp.setPassword(self.password)
        lp.clickLogin()

        if "inventory" in self.driver.current_url:
            assert True
            self.driver.close()
        else:
            self.driver.save_screenshot(".\\Screenshots\\test_login.png")
            self.driver.close()
            assert False