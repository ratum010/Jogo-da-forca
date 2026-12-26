# Jogo da Forca

Jogo da forca em Python com front-end web (Flask, HTML e CSS).
A primeira versão, de terminal, foi escrita por mim com ajuda do Copilot; a versão web foi feita com ajuda do Claude.

## Como rodar

    pip install -r requirements.txt
    python app.py

Abra o link enviado no terminal pelo Flask

## Estrutura

- `jogo.py`: regras do jogo (classe `JogoDaForca`)
- `app.py`: rotas Flask
- `templates/` e `static/`: interface

## Funcionalidades

- O boneco é desenhado a cada erro (6 erros encerram a partida)
- Letras repetidas não são permitidas
- Teclado na tela e físico

As partidas ficam em memória: reiniciar o servidor apaga o progresso.
