# Importa a classe Flask, render_template (para páginas HTML), request (para dados da requisição HTTP) e send_file
from flask import Flask, render_template, request, send_file
# Importa a classe Translator da biblioteca 'translate' para traduzir textos
from translate import Translator
# Importa a biblioteca EasyOCR para reconhecimento óptico de caracteres (extrair texto de imagens)
import easyocr
# Importa o módulo 'io' para manipular fluxos de dados em memória (como arquivos em bytes)
import io


# Cria a instância da aplicação Flask usando o nome do módulo atual para localizar pastas como 'templates'
app = Flask(__name__)


# Define a rota principal ('/') da aplicação (por padrão, aceita requisições GET)
@app.route("/")
def index():
    # Busca e renderiza o arquivo 'index.html' localizado dentro da pasta 'templates'
    return render_template("index.html")


# Define a rota '/textoExtraido' que aceita apenas requisições POST (envio de formulários/arquivos)
@app.route('/textoExtraido', methods=['POST'])
def texto_extraido():
    # Verifica se o campo 'imagem' foi incluído no envio de arquivos da requisição
    if 'imagem' not in request.files:
        return 'Nenhuma imagem enviada', 400  # Retorna erro 400 (Bad Request)

    # Recupera o objeto de arquivo enviado pelo usuário
    imagem = request.files['imagem']

    # Verifica se o usuário enviou o formulário sem escolher um arquivo
    if imagem.filename == '':
        return 'Nenhuma imagem selecionada', 400

    # Inicializa o leitor do EasyOCR para inglês ('en') e português ('pt') rodando na CPU (gpu=False)
    render = easyocr.Reader(['en', 'pt'], gpu=False)

    # Lê os bytes da imagem enviada e executa o OCR para detectar textos
    result = render.readtext(imagem.read())

    # Extrai apenas o texto reconhecido (índice 1 de cada item retornado) e junta tudo com espaços
    texto_extraido = ' '.join([res[1] for res in result])

    # Renderiza 'extracao.html' passando o texto extraído para a variável 'texto' no template
    return render_template('extracao.html', texto=texto_extraido)


# Define a rota '/traducao' que aceita requisições POST
@app.route("/traducao", methods=['POST'])
def traduzir():
    # Instancia o tradutor configurado para traduzir para o português ('pt')
    tradutor = Translator(to_lang='pt')

    # Garante que a lógica execute em requisições POST
    if request.method == 'POST':
        # Obtém o valor do campo 'texto' enviado via formulário (ou string vazia se não existir)
        texto = request.form.get('texto', '')

        # Realiza a tradução do texto
        texto_traduzido = tradutor.translate(texto)

        # Renderiza 'extracao.html' exibindo o texto traduzido
        return render_template('extracao.html', texto=texto_traduzido)

    # Fallback caso a função seja acessada sem POST
    return render_template('extracao.html', texto='')


# Define a rota '/exportar' que aceita requisições POST para preparar a exportação do texto
@app.route('/exportar', methods=['POST'])
def exportar():
    # Garante que a lógica execute em requisições POST
    if request.method == 'POST':
        # Obtém o valor do campo 'texto' enviado pelo formulário (ou string vazia se não existir)
        texto = request.form.get('texto', '')

        # Exibe no terminal o valor recebido pelo POST para diagnóstico
        print("DEBUG TEXTO EXPORTAR:", repr(texto))

        # Codifica o texto em UTF-8 e cria um buffer de bytes em memória
        arquivo_buffer = io.BytesIO(texto.encode('utf-8'))
        return send_file(
            arquivo_buffer,
            mimetype='text/plain; charset=utf-8',
            as_attachment=True,
            download_name='texto_extraido.txt'
        )
    return render_template('exportar_sucesso.html')


# Executa o servidor de desenvolvimento apenas se este arquivo for rodado diretamente
if __name__ == "__main__":
    # debug=True recarrega o servidor ao salvar mudanças e mostra erros detalhados (use apenas em desenvolvimento)
    app.run(debug=True)