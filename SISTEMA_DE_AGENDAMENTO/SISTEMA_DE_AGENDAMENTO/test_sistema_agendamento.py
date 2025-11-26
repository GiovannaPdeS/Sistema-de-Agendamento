import pytest
import threading
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from app import app, lista_agendamentos

# --- CONFIGURAÇÃO SIMPLIFICADA (SEM DOWNLOAD) ---
@pytest.fixture(scope="module")
def driver():
    # 1. Limpa dados antigos
    lista_agendamentos.clear()
    
    # 2. Sobe o site em paralelo
    server_thread = threading.Thread(target=app.run, kwargs={'port': 5000, 'use_reloader': False})
    server_thread.daemon = True
    server_thread.start()
    time.sleep(2) 
    
    # 3. Abre o EDGE direto (Deixa o Selenium se virar para achar o driver)
    navegador = webdriver.Edge()
    
    navegador.implicitly_wait(5)
    yield navegador
    navegador.quit()

# --- CENÁRIOS DE TESTE ---

def test_criar_agendamento_com_sucesso(driver):
    # Acessa o sistema
    driver.get("http://localhost:5000")
    
    # Preenche o formulário
    driver.find_element(By.ID, "campo-paciente").send_keys("Kayla Silva")
    driver.find_element(By.ID, "campo-medico").send_keys("Dr. Estranho")
    driver.find_element(By.ID, "campo-horario").send_keys("14:00")
    
    # Clica para salvar
    driver.find_element(By.ID, "btn-agendar").click()
    
    # Valida se deu certo
    page_content = driver.find_element(By.TAG_NAME, "body").text
    
    # CORREÇÃO AQUI: Removemos o texto errado que estava colado no final
    assert "Kayla Silva" in page_content
    assert "Status: CRIADO" in page_content