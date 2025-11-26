from flask import Flask, render_template_string, request, redirect, url_for
# AQUI ESTÁ A MÁGICA: Importando sua classe original da pasta src
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

try:
    from agendamento import Agendamento
except ImportError:
    # Caso o Python se perca nos caminhos, tentamos importar direto
    from src.agendamento import Agendamento

app = Flask(__name__)

# Banco de dados na memória (Lista simples)
lista_agendamentos = []

# --- HTML (A "Cara" do seu sistema) ---
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Sistema de Agendamento</title>
</head>
<body>
    <h1>Agendamentos Médicos</h1>
    
    <div style="border: 1px solid #ccc; padding: 10px; margin-bottom: 20px;">
        <h3>Novo Agendamento</h3>
        <form action="/criar" method="POST">
            <label>Paciente:</label> <input type="text" name="paciente" id="campo-paciente" required><br><br>
            <label>Médico:</label> <input type="text" name="medico" id="campo-medico" required><br><br>
            <label>Horário:</label> <input type="text" name="horario" id="campo-horario" required><br><br>
            <button type="submit" id="btn-agendar">Confirmar Agendamento</button>
        </form>
    </div>

    <h3>Lista de Consultas</h3>
    <ul id="lista-agendamentos">
        {% for item in agendamentos %}
            <li class="item-agendamento">
                <strong>Paciente:</strong> {{ item.paciente }} | 
                <strong>Médico:</strong> {{ item.medico }} | 
                <strong>Status:</strong> {{ item.status }}
            </li>
        {% endfor %}
    </ul>
</body>
</html>
"""

# --- ROTAS (Onde o Selenium vai navegar) ---

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE, agendamentos=lista_agendamentos)

@app.route('/criar', methods=['POST'])
def criar():
    paciente = request.form.get('paciente')
    medico = request.form.get('medico')
    horario = request.form.get('horario')
    
    # AQUI USAMOS O SEU CÓDIGO: Criando o objeto da sua classe
    nova_consulta = Agendamento(paciente=paciente, medico=medico, horario=horario)
    
    # Salvamos na lista
    lista_agendamentos.append(nova_consulta)
    
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)