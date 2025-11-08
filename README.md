# bot-create-guild-template

Um template de bot para Discord que cria automaticamente a estrutura de um servidor (categorias e canais) a partir de um tema, usando IA (Gemini via `pydantic-ai`). Inclui comando de slash com confirmação via botão e verificação de proprietário do servidor.

## Sumário
- Visão Geral
- Pré-requisitos
- Instalação
- Configuração
- Permissões e Avisos Importantes
- Uso
- Desenvolvimento
- Estrutura do Projeto
- Solução de Problemas
- Licença

## Visão Geral
- Cria servidores temáticos com categorias e canais gerados por IA.
- Comando de slash: `/criar servidor` com parâmetros para tema, divisórias e uso de emojis.
- Apenas o dono do servidor pode confirmar a criação.
- Apaga todas as categorias e canais existentes antes de criar a nova estrutura.

## Pré-requisitos
- `Python 3.12`.
- Uma aplicação/bot no Discord com `BOT_TOKEN`.
- Uma chave de API do Google (`GOOGLE_API_KEY`) para usar o modelo Gemini via `pydantic-ai`.
- Permissões adequadas no servidor (ver seção de Permissões).

## Instalação
Você pode usar PDM (recomendado) ou `venv + pip`.

- Usando PDM:
  - Instale o PDM: `pip install pdm`.
  - Instale dependências: `pdm install`.

- Usando `venv + pip`:
  - Crie e ative o ambiente virtual:
    - Linux/macOS: `python -m venv .venv && source .venv/bin/activate`
    - Windows (PowerShell): `python -m venv .venv; .\.venv\Scripts\Activate.ps1`
  - Instale dependências:
    - `pip install discord-py pydantic-ai pydantic-settings`

## Configuração
- Copie `.env.example` para `.env`.
- Preencha as variáveis:
  - `BOT_TOKEN`: token do bot do Discord.
  - `GOOGLE_API_KEY`: chave de API do Google para o Gemini.

Exemplo de `.env`:
```
BOT_TOKEN=seu_token_aqui
GOOGLE_API_KEY=sua_chave_google_aqui
```

## Permissões e Avisos Importantes
- O bot precisa de permissões para `Gerenciar Canais` (ou `Administrador`) para apagar e criar categorias/canais.
- Este comando APAGA TODAS as categorias e canais existentes no servidor antes de criar a nova estrutura. Use em um servidor de testes primeiro.
- O bot utiliza `Intents.all()`. No Portal de Desenvolvedores do Discord, considere habilitar intents privilegiados conforme necessário (como `Server Members Intent`).

## Uso
- Inicie o bot:
  - Com PDM: `pdm run python main.py`
  - Com Python: `python main.py`
- No servidor onde o bot está presente, use o comando de slash:
  - `/criar servidor`
  - Parâmetros:
    - `tema` (obrigatório): tema do servidor.
    - `divisoria_canais` (opcional): texto da divisória para canais (prefixo nos nomes dos canais).
    - `divisoria_categorias` (opcional): texto da divisória para categorias (prefixo nos nomes das categorias).
    - `usar_emoji` (opcional, booleano): se `true`, usa emojis relevantes no nome dos canais.
- O bot exibirá uma UI com um botão "Confirmar". Apenas o dono do servidor pode confirmar. Após confirmar:
  - Todas as categorias e canais existentes são excluídos.
  - Uma nova estrutura é criada com base na saída da IA.

### Executar com Docker
- Build da imagem: `docker build -t bot-create-guild-template .`
- Executar passando variáveis de ambiente:
  - `docker run --rm -e BOT_TOKEN="seu_token" -e GOOGLE_API_KEY="sua_chave" bot-create-guild-template`
- Usando arquivo `.env`:
  - `docker run --rm --env-file .env bot-create-guild-template`
- Dicas:
  - Garanta que o bot tem permissões no servidor alvo.
  - O `.env` já está ignorado no `.dockerignore`.

## Desenvolvimento
- Entrypoint: `main.py`.
- Bot e carregamento de cogs: `src/app/bot.py`.
- Cogs (comandos): arquivos em `src/cogs/` são carregados automaticamente.
- Serviço de criação via IA: `src/service.py`.
- DTOs e modelos: `src/dto/create_server.py`.
- Utilitário de permissão (dono do servidor): `src/utils/is_guild_owner.py`.

Para adicionar novos comandos:
- Crie um novo arquivo `.py` em `src/cogs/` e registre comandos usando `discord.app_commands`. O bot carregará e sincronizará automaticamente.

## Estrutura do Projeto
```
bot-create-guild-template/
├── main.py
├── pyproject.toml
├── .env.example
├── src/
│   ├── app/
│   │   └── bot.py
│   ├── cogs/
│   │   └── create_guild.py
│   ├── components/
│   │   └── button/
│   │       └── confirm_create_server.py
│   ├── config.py
│   ├── dto/
│   │   └── create_server.py
│   ├── service.py
│   └── utils/
│       └── is_guild_owner.py
```

## Solução de Problemas
- Comando não aparece:
  - Verifique se o bot tem permissão `application.commands` e se está online.
  - Aguarde alguns segundos para sincronização dos comandos (`tree.sync`).
- Erro de permissão ao criar/excluir canais:
  - Garanta `Gerenciar Canais` ou `Administrador` no servidor.
- Falha ao gerar estrutura (IA retorna `None`):
  - Confirme que `GOOGLE_API_KEY` está válida e que há crédito/permite uso do modelo `gemini-2.0-flash`.

## Licença
- MIT. Veja `pyproject.toml` para detalhes de autoria e licença.