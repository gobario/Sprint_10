from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def wait_for_present(self, locator):
        return self.wait.until(
            EC.presence_of_element_located(locator)
        )

    def wait_for_visible(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_all_present(self, locator):
        return self.wait.until(
            EC.presence_of_all_elements_located(locator)
        )

    def wait_for_all_visible(self, locator):
        return self.wait.until(
            EC.visibility_of_all_elements_located(locator)
        )

    def wait_for_clickable(self, locator):
        return self.wait.until(
            EC.element_to_be_clickable(locator)
        )

    def click(self, locator):
        element = self.wait_for_clickable(locator)
        element.click()

    def set_value(self, locator, value):
        element = self.wait_for_visible(locator)
        element.clear()
        element.send_keys(value)

    def get_text(self, locator):
        element = self.wait_for_visible(locator)
        return element.text

    def get_attribute(self, locator, attribute):
        element = self.wait_for_present(locator)
        return element.get_attribute(attribute)

    def is_displayed(self, locator):
        element = self.wait_for_visible(locator)
        return element.is_displayed()

    def is_enabled(self, locator):
        element = self.wait_for_clickable(locator)
        return element.is_enabled()

    def is_selected(self, locator):
        element = self.wait_for_present(locator)
        return element.is_selected()

    def wait_for_selected(self, locator):
        return self.wait.until(
            EC.element_located_to_be_selected(
                locator
            )
        )

    def get_elements_count(self, locator):
        elements = self.wait_for_all_present(locator)
        return len(elements)

    def get_visible_elements_count(self, locator):
        elements = self.wait_for_all_visible(locator)
        return len(elements)

    def wait_for_class(self, locator, class_name):
        return self.wait.until(
            lambda driver: (
                class_name
                in driver.find_element(
                    *locator
                ).get_attribute(
                    "class"
                ).split()
            )
        )

    def wait_for_text(
        self,
        locator,
        text,
        timeout=None,
        poll_frequency=0.5
    ):
        wait = WebDriverWait(
            self.driver,
            timeout or self.wait._timeout,
            poll_frequency=poll_frequency
        )

        return wait.until(
            EC.text_to_be_present_in_element(
                locator,
                text
            )
        )

    def wait_for_invisible(self, locator):
        return self.wait.until(
            EC.invisibility_of_element_located(
                locator
            )
        )

    def hover(self, locator):
        element = self.wait_for_visible(locator)

        ActionChains(
            self.driver
        ).move_to_element(
            element
        ).perform()

    def move_mouse_by_offset(self, x_offset, y_offset):
        ActionChains(
            self.driver
        ).move_by_offset(
            x_offset,
            y_offset
        ).perform()

    def format_locator(self, locator_template, **kwargs):
        by, value = locator_template

        return (
            by,
            value.format(**kwargs)
        )

    def create_page(self, page_class):
        return page_class(
            self.driver
        )