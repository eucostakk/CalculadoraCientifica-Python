# -*- coding: utf-8 -*-

import math
import time
try:
    from google.colab import output
except ImportError:
    output = None

escolhas = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "A", "D"]
def mostrar_resultado(resultado):
    if isinstance(resultado, str):
        print(f"\n⛔Resultado: {resultado}")
    else:
        print(f"\n✅Resultado: {resultado}")
def desligar():
  print("Desligando Calculadora")
  for i in range (13):
    if i == 1 or i == 4 or i == 7 or i == 10:
      if output:
        output.clear()
      print("Carregando .")
      time.sleep(0.5)
    if i == 2 or i == 5 or i == 8 or i == 11:
      if output:
        output.clear()
      print("Carregando ..")
      time.sleep(0.5)
    if i == 3 or i == 6 or i == 9 or i == 12:
      if output:
        output.clear()
      print("Carregando ...")
      time.sleep(0.5)


def soma(a, b):
  return a + b
def subtracao(a, b):
  return a - b 
def multiplicacao(a, b):
  return a * b
def divisao(a, b):
  if b == 0 :
    return "⛔<-ERRO->: Não Pode dividir por zero"
  return a / b 
def potencia(base, expoente):
  if base == 0 and expoente == 0:
    return "⛔<-ERRO->: Valor Indeterminado"
  return base ** expoente 
def raiz(a):
  if a < 0:
    return "⛔<-ERRO->: Resultado não é Real"
  return math.sqrt(a)
def modulo(a):
  return abs(a)


while True:

  print("\n")
  print("-"*2,"="*3,"CALCULADORA","="*3,"-"*2)
  print("[1] - Soma")
  print("[2] - Subtração")
  print("[3] - Multiplicação")
  print("[4] - Divisão")
  print("[D] - Proxima Página")
  print("\n[0] - Fechar CALCULADORA")
  print("-"*2,"="*20,"-"*2)

  op = input("Escolha uma Opção: ").upper()
  while op not in escolhas:
    print(f"\nA Opção {op} Não esta disponivel no catalogo da calculadora, Tente Novamente!")
    op = input("Escolha uma Opção: ").upper()

  if op == "1":
    a = float(input("\nDigite O 1º Valor: "))
    b = float(input("Digite O 2º Valor: "))
    mostrar_resultado(soma(a, b))

  if op == "2":
    a = float(input("\nDigite O 1º Valor: "))
    b = float(input("Digite O 2º Valor: "))
    mostrar_resultado(subtracao(a, b))

  if op == "3":
    a = float(input("\nDigite O 1º Valor: "))
    b = float(input("Digite O 2º Valor: "))
    mostrar_resultado(multiplicacao(a, b))

  if op == "4":
    a = float(input("\nDigite O 1º Valor: "))
    b = float(input("Digite O 2º Valor: "))
    mostrar_resultado(divisao(a, b))
 # Pagina 2     
  if op == "D":
    while True:
      print("\n")
      print("-"*2,"="*3,"CALCULADORA PG.2","="*3,"-"*2)
      print("[5] - Potência")
      print("[6] - Raiz quadrada")
      print("[7] - Valor absoluto")
      print("[A] - Voltar Página")
      print("\n[0] - Fechar CALCULADORA")
      print("-"*2,"="*20,"-"*2)

      op = input("Escolha uma Opção: ").upper()
      while op not in escolhas:
        print(f"\nA Opção {op} Não esta disponivel no catalogo da calculadora, Tente Novamente!")
        op = input("Escolha uma Opção: ").upper()

      if op == "5":
        a = float(input("\nDigite O Valor da Base: "))
        b = float(input("Digite O Valor do Expoente: "))
        mostrar_resultado(potencia(a, b))

      if op == "6":
        a = float(input("\nDigite O Valor: "))
        mostrar_resultado(raiz(a))
      if op == "7":
        a = float(input("\nDigite O Valor: "))
        mostrar_resultado(modulo(a))

      if op == "A":
        break

      if op == "0":
        desligar()
        break
    if op == "0":
        break

# Fechar calculadora
  if op == "0":
    desligar()
    break
if output:
        output.clear()
print("\n--== Calculadora Desligada ==--")
