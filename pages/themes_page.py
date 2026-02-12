from selenium.webdriver.common.by import By
import time

class ThemesPage:

    def __init__(self, driver):
        self.driver = driver

    def open_theme_search(self, name):
        # direct search page (stable way)
        url = f"https://wordpress.org/themes/search/{name}/"
        self.driver.get(url)
        time.sleep(3)

    def result_found(self):
        themes = self.driver.find_elements(By.CLASS_NAME, "theme")
        return len(themes) > 0
