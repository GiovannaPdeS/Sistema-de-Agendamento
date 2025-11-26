import threading
import time
import requests
import sys
from app import app, lista_agendamentos

# --- CONFIGURAÇÃO DO TESTE DE CARGA ---
QTD_USUARIOS = 50        # Vamos simular 50 pessoas
QTD_REQUISICOES = 100    # No total de 100 acessos
URL_ALVO = "http://127.0.0.1:5000"

sucessos = 0
erros = 0

def servidor():
    # Roda o site numa porta diferente para não conflitar
    app.run(port=5000, use_reloader=False)

def usuario_simulado(id):
    global sucessos, erros
    try:
        # Tenta acessar a página inicial
        inicio = time.time()
        resposta = requests.get(URL_ALVO)
        fim = time.time()
        
        tempo = (fim - inicio) * 1000 # converte para ms
        
        if resposta.status_code == 200:
            print(f"[Usuário {id}] Acesso OK - Tempo: {tempo:.2f}ms")
            sucessos += 1
        else:
            print(f"[Usuário {id}] Erro: {resposta.status_code}")
            erros += 1
            
    except Exception as e:
        print(f"[Usuário {id}] Falha de conexão")
        erros += 1

if __name__ == "__main__":
    print(f"--- INICIANDO TESTE DE PERFORMANCE ({QTD_USUARIOS} Threads) ---")
    
    # 1. Sobe o Servidor
    t_server = threading.Thread(target=servidor)
    t_server.daemon = True
    t_server.start()
    time.sleep(2) # Espera o servidor subir
    
    print("Servidor Online! Disparando usuários...")
    start_time = time.time()
    
    threads = []
    # 2. Cria os usuários virtuais
    for i in range(QTD_USUARIOS):
        t = threading.Thread(target=usuario_simulado, args=(i,))
        threads.append(t)
        t.start()
        # Pequena pausa para não travar seu PC de vez
        time.sleep(0.05) 
        
    # 3. Espera todos terminarem
    for t in threads:
        t.join()
        
    total_time = time.time() - start_time
    
    print("\n" + "="*30)
    print("RESUMO DO TESTE DE CARGA")
    print("="*30)
    print(f"Total de Requisições: {QTD_USUARIOS}")
    print(f"Sucessos: {sucessos}")
    print(f"Erros:    {erros}")
    print(f"Tempo Total: {total_time:.2f} segundos")
    print("="*30)