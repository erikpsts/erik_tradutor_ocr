# Importa a classe Flask, render_template (para páginas HTML) e request (para dados da requisição HTTP)
from flask import Flask, render_template, request
import easyocr

# Cria a instância da aplicação Flask usando o nome do módulo atual para localizar pastas como 'templates'
app = Flask(__name__)


# Define a rota principal ('/') da aplicação (por padrão, aceita requisições GET)
@app.route("/")
def index():
    # Busca e renderiza o arquivo 'index.html' localizado dentro da pasta 'templates'
    return render_template("index.html")

@app.route('/textoExtraido', methods = ['POST'])
def texto_extraido():
    if 'imagem' not in request.files:
        return 'Nenhuma imagem enviada', 400
    imagem = request.files['imagem']
    if imagem.filename == '':
        return 'Nenhuma imagem selecionada', 400
    render = easyocr.Reader(['en','pt'], gpu=False)
    result = render.readtext(imagem.read())
    texto_extraido = ' '.join([res(1) for res in result])
    return render_template('extracao.html',texto=texto_extraido)


# Executa o servidor de desenvolvimento apenas se este arquivo for rodado diretamente
if __name__ == "__main__":
    # debug=True recarrega o servidor ao salvar mudanças e mostra erros detalhados (use apenas em desenvolvimento)
    app.run(debug=True)