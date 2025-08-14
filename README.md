
# Telegram Bot no Railway — Starter

Este projeto é um template mínimo para rodar um bot do Telegram no Railway com **long polling**.

## Pré-requisitos
- Conta no Telegram e um bot criado via **@BotFather** (você receberá um **TOKEN**).
- Conta no **Railway** (https://railway.app).
- Git instalado (para subir ao GitHub).

## Arquivos
- `bot.py` — código do bot (responde /start e faz echo das mensagens)
- `requirements.txt` — dependências
- `Procfile` — instrução para o Railway iniciar o processo como worker

## Como testar localmente
1. Crie e ative um ambiente virtual (opcional, mas recomendado):
   - Windows (PowerShell):
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - macOS/Linux (bash/zsh):
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```
2. Instale dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Exporte a variável de ambiente `TOKEN` (substitua pelo seu token do @BotFather):
   - Windows (PowerShell):
     ```powershell
     $env:TOKEN="COLOQUE_SEU_TOKEN_AQUI"
     ```
   - macOS/Linux:
     ```bash
     export TOKEN="COLOQUE_SEU_TOKEN_AQUI"
     ```
4. Rode o bot:
   ```bash
   python bot.py
   ```
5. No Telegram, envie `/start` para o seu bot e teste.

## Deploy no Railway (via GitHub)
1. Suba estes arquivos para um repositório no **GitHub**.
2. No **Railway**, clique em **New Project** → **Deploy from GitHub Repo** e selecione seu repositório.
3. Após criar o serviço, vá em **Settings → Variables** e adicione:
   - `TOKEN` = seu token do bot.
4. Abra a guia **Deployments** e acione **Deploy** (ou aguarde o auto-deploy).
5. Veja **Logs** para confirmar que iniciou sem erros (o bot está pronto quando não houver erros).
6. No Telegram, envie `/start` para testar.

## Observações
- O arquivo `Procfile` usa `worker: python bot.py`, porque é um processo em segundo plano (não precisa de porta web).
- Se você já tem seu próprio `bot.py`, basta substituir o `bot.py` deste template pelo seu, manter `Procfile` e `requirements.txt`, e seguir o mesmo processo.
