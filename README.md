 
 
# 🔁 Live Preview Server

Um **servidor leve e automático de Live Preview** desenvolvido em **FastAPI**, que permite visualizar páginas HTML puras com **atualização automática em tempo real (live reload)** a cada modificação no disco.

Ideal para **desenvolvedores de cursos, protótipos e material didático HTML**, sem a necessidade de configurar bundlers ou ferramentas front-end complexas.

---

## 🚀 Visão Geral

O **Live Preview Server** serve arquivos HTML diretamente de uma pasta local e monitora continuamente as mudanças nesses arquivos.  
Quando um arquivo `.html` é alterado, todos os navegadores conectados são automaticamente recarregados, garantindo um fluxo de edição fluido e imediato.

Nenhum código adicional precisa ser adicionado aos arquivos HTML — o servidor injeta automaticamente o script de reload no momento da entrega da página.

---

## ⚙️ Especificações Técnicas

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **Servidor ASGI**: [Uvicorn](https://www.uvicorn.org/)
- **Hot Reload** via: [Server-Sent Events (SSE)](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- **Injeção Automática** de script no `<body>`
- **Monitoramento de arquivos** assíncrono via `asyncio`
- **Compatibilidade**: Python 3.9+  
- **Sem dependências adicionais externas** (além de FastAPI e Uvicorn)

---

## 📦 Estrutura do Projeto

```

live-preview/
├── main.py       # Servidor principal FastAPI
├── requirements.txt      # Dependências do projeto
└── README.md             # Este documento

````

---

## 🧠 Funcionamento Interno

1. **Serviço de Arquivos HTML:**  
   - O endpoint principal (`/`) serve o arquivo `index.html` da pasta raiz.  
   - Caminhos como `/modulo1/aula2.html` são resolvidos dinamicamente para arquivos reais no sistema de arquivos.  
   - Subpastas são suportadas de forma recursiva.

2. **Injeção de Script Automática:**  
   - Antes de enviar o HTML, o servidor injeta automaticamente um pequeno script JavaScript que conecta o cliente ao endpoint SSE (`/events`).
   - Esse script não precisa estar presente nos arquivos HTML originais.

3. **Monitoramento de Mudanças:**  
   - Um *watcher* baseado em `asyncio` percorre a árvore de diretórios local e registra o `mtime` (modificação) de todos os arquivos `.html`.
   - Quando qualquer arquivo é modificado, todos os clientes conectados recebem o evento `reload`.

4. **Live Reload via SSE:**  
   - O navegador mantém uma conexão persistente com o endpoint `/events`.
   - Ao receber o evento `"reload"`, a página executa `location.reload()`.

---

## 🧩 Instalação

1. Clone este repositório:

```bash
   git clone https://github.com/<seu-usuario>/live-preview.git
   cd live-preview
````

2. Crie e ative um ambiente virtual (opcional, mas recomendado):

```bash
   python3 -m venv .venv
   source .venv/bin/activate   # Linux/macOS
   .venv\Scripts\activate      # Windows
   ```

3. Instale as dependências:

```bash
   pip install -r requirements.txt
   ```

---

## 📄 `requirements.txt`

O arquivo `requirements.txt` deve conter:

```text
fastapi>=0.115.0
uvicorn>=0.31.0
```

---

## ▶️ Execução

Inicie o servidor com:

```bash
python main.py
```

ou, opcionalmente, com o `uvicorn` diretamente:

```bash
uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

Acesse o servidor em:
👉 [http://localhost:8000/](http://localhost:8000/)

---

## 🧰 Uso Prático

1. Coloque seus arquivos HTML na mesma pasta onde o script `main.py` está.
2. Execute o servidor.
3. Abra o navegador no endereço mostrado (padrão: `http://127.0.0.1:8000/`).
4. Edite o HTML — ao salvar, a página recarrega automaticamente.

### Exemplo de Estrutura de Arquivos

```
curso-html/
├── index.html
├── modulo1/
│   ├── aula1.html
│   └── aula2.html
└── main.py
```

---

## 🔬 Parâmetros e Configuração

Por padrão:

* Porta: `8000`
* Host: `127.0.0.1`
* Pasta raiz (ROOT): diretório atual (`./`)

Futuramente pode ser adicionado suporte a:

* Argumentos CLI (ex: `--dir` para definir diretório raiz)
* Extensão de monitoramento para `.css` e `.js` com atualização parcial

---

## 🧱 Exemplo de Injeção Automática

O servidor injeta o seguinte script **no final do `<body>`** antes de enviar o HTML:

```html
<script>
const evt = new EventSource("/events");
evt.onmessage = e => { if (e.data === "reload") location.reload(); };
console.log("%c🔁 Live Preview conectado", "color: lime;");
</script>
```

Nenhuma modificação manual é necessária nos arquivos HTML originais.

---

## 🧩 Compatibilidade

* Navegadores modernos com suporte a **EventSource** (SSE):

  * Chrome, Edge, Firefox, Safari, Brave
* Sistemas operacionais:

  * Linux, macOS, Windows

---

## 🧠 Benefícios

✅ Zero configuração de front-end
✅ Funciona com HTML puro
✅ Atualização instantânea de todas as janelas abertas
✅ Ideal para cursos, protótipos, e documentação técnica
✅ Código minimalista e assíncrono
✅ Nenhuma dependência adicional além do FastAPI/Uvicorn

---

## ⚖️ Licença

Este projeto é distribuído sob a licença **MIT License**.
Sinta-se livre para utilizar, modificar e redistribuir conforme necessário.

---

## ✍️ Autor

**Gleison Luiz**
Desenvolvedor Sênior — Especialista em arquitetura e engenharia de software.

 
