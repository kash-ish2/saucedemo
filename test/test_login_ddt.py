from pages.login import LoginPage
from utilities.readExcel import getRowCount, getCellData


class Test_Login_DDT:

    baseURL = "https://www.saucedemo.com/"
    path = "excel/LoginData.xlsx"

    def test_login_ddt(self, setup, ):

        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.driver.implicitly_wait(5)

        lp = LoginPage(self.driver)

        rows = getRowCount(self.path, "Sheet1")

        for r in range(2, rows + 1):
            self.driver.get(self.baseURL)
            username = getCellData(self.path, "Sheet1", r, 1)
            password = getCellData(self.path, "Sheet1", r, 2)
            lp.setUsername(username)
            lp.setPassword(password)
            lp.clickLogin()

            print("Testing user:", username)
            if "inventory" in self.driver.current_url:
                print("Login success")

                # Logout so next test starts clean
                self.driver.find_element("id", "react-burger-menu-btn").click()
                self.driver.find_element("id", "logout_sidebar_link").click()

            else:
                print("Login failed")

         # Close browser after all iterations
        self.driver.quit()