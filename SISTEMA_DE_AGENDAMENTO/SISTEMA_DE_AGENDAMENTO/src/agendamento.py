class Agendamento:
    """Controla o ciclo de vida de uma consulta médica."""
    def __init__(self, paciente, medico, horario: str):
        self.paciente = paciente
        self.medico = medico
        self.horario = horario
        self.status = "CRIADO"
