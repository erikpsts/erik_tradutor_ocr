# Importa a classe Flask, render_template (para páginas HTML) e request (para dados da requisição HTTP)
from flask import Flask, render_template, request

# Cria a instância da aplicação Flask usando o nome do módulo atual para localizar pastas como 'templates'
app = Flask(__name__)


# Define a rota principal ('/') da aplicação (por padrão, aceita requisições GET)
@app.route("/")
def index():
    # Busca e renderiza o arquivo 'index.html' localizado dentro da pasta 'templates'
    return render_template("index.html")


# Executa o servidor de desenvolvimento apenas se este arquivo for rodado diretamente
if __name__ == "__main__":
    # debug=True recarrega o servidor ao salvar mudanças e mostra erros detalhados (use apenas em desenvolvimento)
    app.run(debug=True)