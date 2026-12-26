"""Regras do Jogo da Forca, sem nada de web."""
import random
import string

PALAVRAS = {"python": "linguagem de programação", "frutas": "alimentos", "programacao": "atividade de escrever código", "computador": "máquina eletrônica", "teclado": "periférico de entrada", "mouse": "periférico de entrada",
            "monitor": "periférico de saída", "internet": "rede global de computadores", "desenvolvimento": "processo de criação de software", "linguagem": "sistema de comunicação"}
MAX_ERROS = 6


class JogoDaForca:
    def __init__(self, palavra=None):
        self.palavra = palavra or random.choice(list(PALAVRAS))
        self.jogadas = []

    @property
    def dica(self):
        return PALAVRAS.get(self.palavra, "")

    @property
    def erros(self):
        return sum(letra not in self.palavra for letra in self.jogadas)

    @property
    def palavra_oculta(self):
        return [l if l in self.jogadas else "" for l in self.palavra]

    @property
    def venceu(self):
        return all(self.palavra_oculta)

    @property
    def perdeu(self):
        return self.erros >= MAX_ERROS

    @property
    def terminou(self):
        return self.venceu or self.perdeu

    def jogar(self, letra):
        letra = letra.strip().lower()
        if self.terminou:
            return ""
        if len(letra) != 1 or letra not in string.ascii_lowercase:
            return "Digite uma letra de A a Z."
        if letra in self.jogadas:
            return "Letra já digitada."
        self.jogadas.append(letra)
        return "" if letra in self.palavra else "Letra errada, tente outra."
