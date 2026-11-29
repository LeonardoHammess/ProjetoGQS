"""CT-001: autenticação com credenciais válidas."""

from selenium.webdriver.chrome.webdriver import WebDriver

from login_utils import realizar_login


def executar():
    """Verifica a autenticação com credenciais válidas."""
    driver = WebDriver()

    try:
        mensagem = realizar_login(
            driver, "tomsmith", "SuperSecretPassword!"
        )

        assert "You logged into a secure area!" in mensagem
        assert driver.current_url.endswith("/secure")

        print("CT-001 APROVADO:", mensagem)

    finally:
        driver.quit()


if __name__ == "__main__":
    executar()
