import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pytest_html import extras

BASE_PATH = r"C:\Users\sande\OneDrive\Documentos\selenium_p3tarea4\aplicacion_web"
LOGIN_FILE = "file:///" + BASE_PATH.replace("\\", "/") + "/login.html"


@pytest.fixture
def driver():
    """Inicializa el navegador Chrome y abre login.html."""
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options,
    )
    driver.get(LOGIN_FILE)
    yield driver
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Después de ejecutar cada test ('call'), toma un screenshot en
    formato base64 y lo incrusta directamente en el reporte HTML.
    Al hacer clic en la imagen, se abre en una nueva pestaña/ventana.
    """
    outcome = yield
    rep = outcome.get_result()

    if rep.when != "call":
        return

    driver = item.funcargs.get("driver", None)
    if driver is None:
        return

    png_base64 = driver.get_screenshot_as_base64()

    img_html = f"""
    <div style="width: 100%; margin: 12px 0; text-align: center;">
      <p><strong>Screenshot:</strong></p>
      <a href="data:image/png;base64,{png_base64}" target="_blank">
        <img src="data:image/png;base64,{png_base64}"
             alt="screenshot"
             style="
               display: inline-block;
               width: 100%;
               max-width: 1000px;
               height: auto;
               object-fit: contain;
               border: 1px solid #ccc;
               border-radius: 4px;
               padding: 4px;
               background: #f9f9f9;
               cursor: pointer;
             " />
      </a>
      <p style="font-size: 12px; color: #555;">
        (Haz clic en la imagen para verla en una pestaña nueva)
      </p>
    </div>
    """

    extra = getattr(rep, "extra", [])
    extra.append(extras.html(img_html))
    rep.extra = extra
