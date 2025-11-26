from locust import HttpUser, task, between

class UsuarioSistema(HttpUser):
    wait_time = between(1, 3)

    @task
    def carregar_pagina_inicial(self):
        self.client.get("/")

    @task
    def criar_agendamento(self):
        self.client.post("/criar", data={
            "paciente": "Teste Performance",
            "medico": "Dr. Robô",
            "horario": "10:00"
        })