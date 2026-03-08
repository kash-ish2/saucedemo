import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pytest_metadata.plugin import metadata_key, metadata


@pytest.fixture()
def setup():

    chrome_options = webdriver.ChromeOptions()

    chrome_options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    })

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )

    yield driver
    driver.quit()


def pytest_configure(config):
    config.stash[metadata_key]["project_name"] = "Sauce Demo Website"
    config.stash[metadata_key]["tester_name"] = "Kashish Tiwari"


@pytest.mark.optionalhook
def pytest_metadata(metadata):
    metadata.pop('JAVA_HOME', None)