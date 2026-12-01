# Menu do Jokenpo
jogo = "Bem - vindos ao JOKENPO 🕹️| ✂️| 📋"
iniciar_jogo = "Menu do jogo JOKENPO 🕹️"

op1 = "Pedra = 1"
op2 = "Papel = 2"
op3 = "Tesoura = 3"


nome = str(input("Para iniciar a partida, digite seu nome: "))
print(f"Bom jogo, {nome}!🤝")

print("\n--- REGRAS DO JOGO ---")
print("Pedra vence Tesoura")
print("Tesoura vence Papel")
print("Papel vence Pedra")
print("Empates não contam como vitória.")
print("Quem conseguir 3 vitórias primeiro ganha!")

print(f"\n{iniciar_jogo}")
print(op1)
print(op2)
print(op3)

opcoes = ["Pedra", "Papel", "Tesoura"]

jogar_novamente = 1

while jogar_novamente == 1:
  contador = 0
  vitorias_jogador = 0
  vitorias_maquina = 0
  empates = 0
  derrotas = 0
  historico = []

  while vitorias_jogador < 3 and vitorias_maquina < 3:
    print("\nEscolha uma opção:")
    print("1 - Pedra")
    print("2 - Papel")
    print("3 - Tesoura")
    print("0 - Sair")

    usuario = int(input("Digite sua escolha: "))

    if usuario == 0:
      print("Saindo do jogo...")
      jogar_novamente = 0
      break

    if usuario < 1 or usuario > 3:
      print("Opção inválida!")
      continue

    maquina = (contador % 3) + 1
    contador += 1

    print(f"\nVocê jogou: {opcoes[usuario - 1]}")
    print(f"A máquina jogou: {opcoes[maquina - 1]}")

    # Lógica do jogo
    if usuario == maquina:
      print("Empate!")
      empates += 1
      resultado = "Empate"

    elif (usuario == 1 and maquina == 3) or \
         (usuario == 2 and maquina == 1) or \
         (usuario == 3 and maquina == 2):
      print("Você venceu a rodada!")
      vitorias_jogador += 1
      resultado = "Vitória do jogador"

    else:
      print("A máquina venceu a rodada!")
      vitorias_maquina += 1
      derrotas += 1
      resultado = "Vitória da máquina"

    # Armazenar histórico
    historico.append(
      f"Você: {opcoes[usuario - 1]} | "
      f"Máquina: {opcoes[maquina - 1]} | "
      f"Resultado: {resultado}"
    )

    # Placar
    print("\n--- PLACAR ---")
    print(f"Vitórias: {vitorias_jogador}")
    print(f"Derrotas: {derrotas}")
    print(f"Empates: {empates}")

  if jogar_novamente == 0:
    break

  # Resultado final
  if vitorias_jogador == 3:
    print(f"\nParabéns, {nome}! Você venceu o jogo!🏆| 🥇| 🎉!")
  elif vitorias_maquina == 3:
    print("\nA máquina venceu o jogo!🏆| 🥇| 🎉!")

  # Placar final
  print("\n--- PLACAR FINAL ---")
  print(f"Vitórias: {vitorias_jogador}")
  print(f"Derrotas: {derrotas}")
  print(f"Empates: {empates}")

  # Histórico
  print("\n--- HISTÓRICO DAS RODADAS ---")
  for rodada in historico:
    print(rodada)

  # Jogar novamente
  print("\nDeseja jogar novamente?")
  print("1 - Sim")
  print("0 - Não")
  jogar_novamente = int(input("Digite sua opção: "))

print("\nObrigado por jogar!♥️")
