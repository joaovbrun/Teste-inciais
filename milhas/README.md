# Monitor pessoal de milhas ✈️

Procura passagens em milhas (Europa e EUA, sem data definida) e manda um alerta
no seu Telegram no estilo dos canais: cartão com a rota + datas disponíveis,
com 🆕 nas datas que acabaram de aparecer e o preço estimado em reais pelo milheiro.

> Uso pessoal, no seu computador, com poucas buscas por dia. Os termos dos
> programas de milhas costumam proibir automação; o risco é baixo neste ritmo,
> mas não é zero. O monitor **não** usa disfarce, proxy nem quebra de captcha:
> se o site pedir captcha, ele para e te avisa no Telegram.

## Como funciona

1. Monta uma fila com todas as buscas: origens × destinos × próximos meses (ida e volta).
2. A cada execução faz só algumas buscas (padrão 12), em rodízio, com pausa entre elas.
3. A **1ª vez** que uma busca roda, só registra o que existe (não alerta).
4. Depois, alerta quando aparece **data nova** ou a mesma data **fica mais barata**,
   desde que abaixo do seu limite de milhas.
5. Gera o cartão (imagem) e envia no Telegram.

Tudo é configurado em `config.yaml` (origens, destinos, limites, milheiro, ritmo).

## Instalação no Windows

1. Instale o **Python 3.12+** (python.org; marque *Add python.exe to PATH*),
   o **Git** e o **Google Chrome**.
2. No *Prompt de Comando*:
   ```bat
   git clone https://github.com/joaovbrun/Teste-inciais.git
   cd Teste-inciais
   git checkout claude/car-rental-porto-alegre-eclh9t
   py -m pip install -r milhas\requirements.txt
   py -m playwright install chromium
   ```

## Robô do Telegram

1. No Telegram, fale com **@BotFather** → `/newbot` → escolha nome e usuário.
   Ele te dá um **token** (guarde, é como uma senha).
2. Mande qualquer mensagem para o seu robô novo.
3. Abra no navegador `https://api.telegram.org/bot<SEU_TOKEN>/getUpdates`
   e copie o número em `"chat":{"id": ...}`.
4. Salve os dois no Windows (depois feche e abra o Prompt de novo):
   ```bat
   setx TELEGRAM_BOT_TOKEN "seu_token_aqui"
   setx TELEGRAM_CHAT_ID "seu_chat_id_aqui"
   ```
5. Teste:
   ```bat
   py -m milhas.main --teste-telegram
   ```
   Deve chegar um cartão de exemplo (GRU → GVA) no seu Telegram.

## Comandos

| Comando | O que faz |
|---|---|
| `py -m milhas.main --teste-telegram` | Envia um alerta de exemplo |
| `py -m milhas.main --demo --seco` | Testa o fluxo com dados falsos, sem enviar (cartões em `milhas\saida\`) |
| `py -m milhas.login <programa>` | Abre o Chrome do monitor para você entrar na sua conta |
| `py -m milhas.main` | Execução real |

## Rodar sozinho (Agendador de Tarefas)

A cada 6 horas (troque o caminho pelo da sua pasta):
```bat
schtasks /Create /TN "MonitorMilhas" /SC HOURLY /MO 6 /TR "cmd /c cd /d C:\caminho\Teste-inciais && py -m milhas.main >> milhas\dados\log.txt 2>&1"
```
O computador precisa estar ligado e com você logado no Windows (o Chrome abre uma janela).

## Estrutura

```
milhas/
  config.yaml         rotas, limites, milheiro, ritmo
  main.py             fila em rodízio, histórico, alertas, envio
  historico.py        SQLite: datas vistas (selo 🆕) e posição da fila
  alertas.py          filtro por limite + texto do Telegram
  cartao.py           imagem do alerta (HTML -> PNG)
  telegram.py         envio (token via variável de ambiente)
  login.py            login manual no programa (perfil salvo só no seu PC)
  coletores/
    base.py           interface de um coletor
    navegador.py      base para coletores que usam o seu Chrome
    demo.py           dados de exemplo para testes
```

## Próximo passo

Escrever o coletor do primeiro programa (ex.: `coletores/qatar_avios.py`) e
ativá-lo em `programas:` no `config.yaml`. Isso precisa ser testado no seu
computador, porque os sites de milhas bloqueiam acesso vindo de servidores.
