import pytest
from selenium import webdriver

@pytest.fixture()
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--incognito")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)

    yield driver
    driver.quit()

#@pytest.hookimpl(tryfirst=True, hookwrapper=True)
#def pytest_runtest_makereport(item, call):

#    outcome = yield
#    report = outcome.get_result()
#    extra = getattr(report, "extra", [])

#    if report.when == "call" or report.when == "setup":
#        xfail = hasattr(report, "wasxfail")
#        if (report.failed and not xfail) or (report.skipped and xfail):
#            if "driver" in item.fixturenames:
#                driver_fixture = item.funcargs.get("driver")
#                if driver_fixture:
#                    os.makedirs("assets", exist_ok=True)
                    
#                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#                    test_name = item.name
#                    screenshot_path = f"assets/{test_name}_{timestamp}.png"

#                    driver_fixture.save_screenshot(screenshot_path)

#                    html = f'<div><img src="{screenshot_path}" alt="screenshot" style="width:304px;height:228px;" ' \
#                            f'onclick="window.open(this.src)" align="right"/></div>'
#                    extra.append(pytest_html.extras.html(html))
#        report.extra = extra