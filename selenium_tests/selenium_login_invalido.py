"""CT-002: autenticação com credenciais inválidas."""

from selenium.webdriver.chrome.webdriver import WebDriver

from login_utils import realizar_login


def executar():
    """Verifica a rejeição de credenciais inválidas."""
    driver = WebDriver()

    try:
        mensagem = realizar_login(
            driver, "usuario_invalido", "senha_errada"
        )

        assert "Your username is invalid!" in mensagem
        assert driver.current_url.endswith("/login")

        print("CT-002 APROVADO:", mensagem)

    finally:
        driver.quit()


if __name__ == "__main__":
    executar()
