"""Funções compartilhadas pelos testes de login."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def realizar_login(driver, nome, senha):
    """Preenche o formulário e retorna a mensagem de autenticação."""
    driver.get("https://the-internet.herokuapp.com/login")
    wait = WebDriverWait(driver, 10)

    usuario = wait.until(
        EC.visibility_of_element_located((By.ID, "username"))
    )
    usuario.send_keys(nome)

    campo_senha = wait.until(
        EC.visibility_of_element_located((By.ID, "password"))
    )
    campo_senha.send_keys(senha)

    botao = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type=submit]"))
    )
    botao.click()

    return wait.until(
        EC.visibility_of_element_located((By.ID, "flash"))
    ).text
