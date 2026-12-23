import html
import os
import unittest
from datetime import datetime

from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


BASE_URL = "https://coldennn.github.io/Cozy_Bean/"
TESTING_URL = BASE_URL + "testing.html"
MENU_URL = BASE_URL + "menu.html"


class CozyBeanSeleniumTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")
        # Selenium Manager automatically finds/downloads a compatible driver.
        cls.driver = webdriver.Chrome(options=options)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

    def setUp(self):
        self.driver.get(TESTING_URL)
        self.driver.implicitly_wait(0)

    def test_01_implicit_wait(self):
        """Check that implicit wait finds an element added after a delay."""
        self.driver.implicitly_wait(6)
        self.driver.find_element(By.ID, "implicit-trigger").click()

        result = self.driver.find_element(By.ID, "implicit-result")
        self.assertEqual(
            result.text,
            "Implicit wait: element appeared!"
        )
        self.driver.implicitly_wait(0)

    def test_02_explicit_wait(self):
        """Wait for one specific element using an expected condition."""
        self.driver.find_element(By.ID, "explicit-trigger").click()

        wait = WebDriverWait(self.driver, 8)
        result = wait.until(
            EC.visibility_of_element_located((By.ID, "explicit-result"))
        )
        self.assertIn("Explicit wait", result.text)

    def test_03_fluent_wait(self):
        """Use WebDriverWait with a custom polling interval and ignored exception."""
        self.driver.find_element(By.ID, "fluent-trigger").click()

        fluent_wait = WebDriverWait(
            self.driver,
            timeout=10,
            poll_frequency=0.3,
            ignored_exceptions=(NoSuchElementException,)
        )
        result = fluent_wait.until(
            EC.visibility_of_element_located((By.ID, "fluent-result"))
        )
        self.assertIn("Fluent wait", result.text)

    def test_04_action_chains(self):
        """Perform hover, double-click and right-click with ActionChains."""
        card = self.driver.find_element(By.ID, "action-card")
        actions = ActionChains(self.driver)

        actions.move_to_element(card).perform()
        hover_result = self.driver.find_element(By.ID, "hover-result")
        self.assertIn("Hover detected", hover_result.text)

        actions.double_click(card).perform()
        double_result = self.driver.find_element(By.ID, "double-result")
        self.assertIn("Double-click detected", double_result.text)

        actions.context_click(card).perform()
        context_result = self.driver.find_element(By.ID, "context-result")
        self.assertIn("Right-click detected", context_result.text)

    def test_05_select_class(self):
        """Sort menu products using Selenium Select class."""
        self.driver.get(MENU_URL)
        self.driver.implicitly_wait(5)

        price_filter_element = self.driver.find_element(By.ID, "priceFilter")
        price_filter = Select(price_filter_element)
        price_filter.select_by_value("low")

        self.assertEqual(
            price_filter.first_selected_option.get_attribute("value"),
            "low"
        )
        self.driver.implicitly_wait(0)


class HTMLTestResult(unittest.TextTestResult):
    """Collect test results so the same unittest run can create an HTML report."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.test_details = []

    def addSuccess(self, test):
        super().addSuccess(test)
        self.test_details.append((str(test), "PASSED", ""))

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.test_details.append((str(test), "FAILED", self._exc_info_to_string(err, test)))

    def addError(self, test, err):
        super().addError(test, err)
        self.test_details.append((str(test), "ERROR", self._exc_info_to_string(err, test)))

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self.test_details.append((str(test), "SKIPPED", reason))


class HTMLTestRunner(unittest.TextTestRunner):
    resultclass = HTMLTestResult


def create_html_report(result):
    os.makedirs("reports", exist_ok=True)

    total = result.testsRun
    failed = len(result.failures)
    errors = len(result.errors)
    skipped = len(result.skipped)
    passed = total - failed - errors - skipped

    rows = []
    for name, status, details in result.test_details:
        rows.append(
            "<tr>"
            f"<td>{html.escape(name)}</td>"
            f"<td class='{status.lower()}'>{status}</td>"
            f"<td><pre>{html.escape(details)}</pre></td>"
            "</tr>"
        )

    report = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Cozy Bean Selenium Test Report</title>
<style>
body {{ font-family: Arial, sans-serif; margin: 40px; color: #35271e; background: #f8f4ef; }}
main {{ max-width: 1100px; margin: auto; background: white; padding: 30px; border-radius: 12px; }}
h1 {{ color: #704727; }}
.summary {{ display: flex; flex-wrap: wrap; gap: 12px; margin: 25px 0; }}
.summary div {{ padding: 15px 22px; border-radius: 8px; background: #f2e9df; }}
table {{ width: 100%; border-collapse: collapse; }}
th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #e6ddd4; vertical-align: top; }}
th {{ background: #704727; color: white; }}
.passed {{ color: #16803c; font-weight: bold; }}
.failed, .error {{ color: #c62828; font-weight: bold; }}
.skipped {{ color: #9a6b20; font-weight: bold; }}
pre {{ white-space: pre-wrap; max-width: 600px; }}
</style>
</head>
<body>
<main>
<h1>Cozy Bean — Selenium Test Report</h1>
<p>Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
<div class="summary">
<div><strong>Total:</strong> {total}</div>
<div><strong>Passed:</strong> {passed}</div>
<div><strong>Failed:</strong> {failed}</div>
<div><strong>Errors:</strong> {errors}</div>
<div><strong>Skipped:</strong> {skipped}</div>
</div>
<table>
<thead><tr><th>Test case</th><th>Status</th><th>Details</th></tr></thead>
<tbody>{''.join(rows)}</tbody>
</table>
</main>
</body>
</html>"""

    report_path = os.path.join("reports", "selenium_report.html")
    with open(report_path, "w", encoding="utf-8") as report_file:
        report_file.write(report)

    print(f"\nHTML report saved to: {report_path}")


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(CozyBeanSeleniumTests)
    runner = HTMLTestRunner(verbosity=2)
    test_result = runner.run(suite)
    create_html_report(test_result)
