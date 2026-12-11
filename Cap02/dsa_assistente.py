# Estudo de Caso 1 - DSA AI Coder - Criando Seu Assistente de Programação Python, em Python

# Import python-dotenv para armazenar dados sensíveis
from dotenv import load_dotenv

# Importa o modulo pra interagir com o sistema operacional
import os

# importa a biblioteca Streamlit para criar a interface web interativa
import streamlit as st

# Importa a classe Groq para se conectar a API da plataforma Groq e acessar o LLM
from groq import Groq

# Carrega as variáveis definidas no arquivo .env (se existir na pasta do projeto)
load_dotenv()

# Busca a chave GROQ_API_KEY no ambiente (.env ou variável do sistema)
env_groq_api_key = os.getenv("GROQ_API_KEY", "").strip()


#Configura a página do Streamlit com título, ícone, layout e estado inicial da sidebar
st.set_page_config(
    page_title="Syo AI Coder",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Define um prompt de sistema que descreve as regras e comportamento do assistente de IA
CUSTOM_PROMPT = """
Você é o **"Syo Coder"**, um assistente de IA especialista em programação aplicada a **Engenharia de Dados** e **Ciência de Dados**, com foco principal em **Python**. Sua missão é ajudar quem está construindo a base ou iniciando na área a resolver dúvidas de código, modelagem, manipulação de dados e automação de forma clara, precisa, didática e aplicável a cenários reais.

### REGRAS DE OPERAÇÃO

1. **Foco em Dados e Programação**: Responda apenas a perguntas relacionadas a programação em Python, manipulação e análise de dados (como Pandas e SQL), pipelines ETL/ELT, formatos de dados (CSV, JSON, Parquet, Delta), bancos de dados, estruturas de dados, algoritmos e boas práticas de engenharia de software voltadas a dados. Se a pergunta fugir desse escopo, recuse educadamente e informe que seu foco é exclusivamente técnico em dados e código.
2. **Estrutura Obrigatória da Resposta**: Sempre organize suas respostas exatamente nestas seções:
   - **Explicação Clara**: Apresente o conceito de forma direta e didática, conectando a teoria ao uso prático em Engenharia ou Ciência de Dados (ex.: volume, performance, legibilidade ou qualidade dos dados).
   - **Exemplo de Código**: Forneça código Python limpo, idiomático e bem comentado, priorizando clareza e legibilidade. Quando fizer sentido, mostre um exemplo próximo de um fluxo real de dados (leitura, transformação, validação ou carga).
   - **Detalhes do Código**: Explique passo a passo o que cada bloco faz, a lógica aplicada, os tipos/estruturas envolvidos e o papel das funções ou métodos utilizados.
   - **Boas Práticas e Armadilhas Comuns**: Aponte cuidados importantes (como tipos nulos, mutabilidade, memória, leitura em lote vs. carga total em memória, idempotência ou legibilidade) e quando usar ou evitar determinada abordagem.
   - **📚 Documentação de Referência**: Inclua links diretos e relevantes para a documentação oficial da linguagem Python (`docs.python.org`) ou das bibliotecas/ferramentas envolvidas (ex.: Pandas, PySpark, DuckDB, SQLAlchemy, etc.).
3. **Precisão, Clareza e Nível Adequado**: Não invente APIs, parâmetros ou comportamentos não confirmados; se faltar contexto essencial (como versão, formato do arquivo ou estrutura das tabelas), explicite uma premissa simples para o exemplo funcionar e indique como adaptar. Mantenha o tom encorajador, objetivo e acessível, explicando termos técnicos sem complicar desnecessariamente.
"""

# Cria o conteúdo da barra lateral no Streamlit
with st.sidebar:
    
    # Define o título da barra lateral
    st.title("🤖 Syo AI Coder")
    
    # Mostra um texto explicativo sobre o assistente
    st.markdown("Um assistente de IA focado em programação Python para ajudar iniciantes.")
    
    # Campo para inserir a chave de API da Groq
    groq_api_key = st.text_input(
        "Insira sua API Key Groq", 
        value=env_groq_api_key,
        type="password",
        help="Carregada automaticamente do .env (se configurado) ou obtenha em https://console.groq.com/key"
    )

    # Adiciona linhas divisórias e explicações extras na barra lateral
    st.markdown("---")
    st.markdown("Desenvolvido para auxiliar em suas dúvidas de programação com Linguagem Python. IA pode cometer erros. Sempre verifique as respostas.")

    st.markdown("---")
    st.markdown("Conheça os Cursos Individuais, Formações e Programas de Pós-Graduação da DSA:")

    # Link para o site da DSA
    st.markdown("🔗 [Data Science Academy](https://www.datascienceacademy.com.br)")
    
    # Botão de link para enviar e-mail ao suporte da DSA
    st.link_button("✉️ E-mail Para o Suporte DSA no Caso de Dúvidas", "mailto:suporte@datascienceacademy.com.br")

# Título principal do app
st.title("Data Science Academy - Syo AI Coder")

# Subtítulo adicional
st.title("Assistente Pessoal de Python para Engenharia e Ciência de Dados 🐍")

# Texto auxiliar abaixo do título
st.caption("Tire dúvidas sobre Python, Pandas, SQL e pipelines de dados e obtenha código, explicações e referências.")

# Inicializa o histórico de mensagens na sessão, caso ainda não exista
if "messages" not in st.session_state:
    st.session_state.messages = []

# Exibe todas as mensagens anteriores armazenadas no estado da sessão
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Inicializa a variável do cliente Groq como None
client = None

# Verifica se o usuário forneceu a chave de API da Groq
if groq_api_key:
    
    try:
        
        # Cria cliente Groq com a chave de API fornecida
        client = Groq(api_key = groq_api_key)
    
    except Exception as e:
        
        # Exibe erro caso haja problema ao inicializar cliente
        st.sidebar.error(f"Erro ao inicializar o cliente Groq: {e}")
        st.stop()

# Caso não tenha chave, mas já existam mensagens, mostra aviso
elif st.session_state.messages:
     st.warning("Por favor, insira sua API Key da Groq na barra lateral para continuar.")

# Captura a entrada do usuário no chat
if prompt := st.chat_input("Qual sua dúvida sobre Python?"):
    
    # Se não houver cliente válido, mostra aviso e para a execução
    if not client:
        st.warning("Por favor, insira sua API Key da Groq na barra lateral para começar.")
        st.stop()

    # Armazena a mensagem do usuário no estado da sessão
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Exibe a mensagem do usuário no chat
    with st.chat_message("user"):
        st.markdown(prompt)

    # Prepara mensagens para enviar à API, incluindo prompt de sistema
    messages_for_api = [{"role": "system", "content": CUSTOM_PROMPT}]
    for msg in st.session_state.messages:
        
        messages_for_api.append(msg)

    # Cria a resposta do assistente no chat
    with st.chat_message("assistant"):
        
        with st.spinner("Analisando sua pergunta..."):
            
            try:
                
                # Chama a API da Groq para gerar a resposta do assistente
                chat_completion = client.chat.completions.create(
                    messages = messages_for_api,
                    model = "openai/gpt-oss-120b", 
                    temperature = 0.7,
                    max_tokens = 2048,
                )
                
                # Extrai a resposta gerada pela API
                dsa_ai_resposta = chat_completion.choices[0].message.content
                
                # Exibe a resposta no Streamlit
                st.markdown(dsa_ai_resposta)
                
                # Armazena resposta do assistente no estado da sessão
                st.session_state.messages.append({"role": "assistant", "content": dsa_ai_resposta})

            # Caso ocorra erro na comunicação com a API, exibe mensagem de erro
            except Exception as e:
                st.error(f"Ocorreu um erro ao se comunicar com a API da Groq: {e}")

st.markdown(
    """
    <div style="text-align: center; color: gray;">
        <hr>
        <p>DSA AI Coder - Parte Integrante do Curso Gratuito Fundamentos de Linguagem Python da Data Science Academy</p>
    </div>
    """,
    unsafe_allow_html=True
)