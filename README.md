# Orbito-n

*Leia a versão em Português abaixo.* / *Read the Portuguese version below.*

## Description
Orbito-n is a terminal-based digital adaptation of the dynamic strategy board game, Orbito, written entirely in Python. In this game, players place their pieces on the board aiming to create a continuous line to win. However, there is a twist: after every turn, the board's orbits rotate, shifting all the pieces! This project features dynamic board sizing, a local two-player mode, and an AI opponent with two difficulty levels.

## Prerequisites
To run this game, you need to have **Python 3** installed on your computer. You can download it from [python.org](https://www.python.org/).

## How to Play (Parameters)
The main function to start the game is `orbito(n, modo, jog)`. You can customize your match using the following parameters:

* **`n` (int):** The number of orbits on the board. Choose a number between `2` and `5`. The board size will be `2*n x 2*n`.
* **`modo` (str):** The game mode. 
  * `"facil"`: Play against an easy AI.
  * `"normal"`: Play against a standard AI.
  * `"2jogadores"`: Local 2-player mode.
* **`jog` (str):** The piece the starting player will use. 
  * `'X'`: Black pieces.
  * `'O'`: White pieces.

## How to Run the Game
Since Python scripts do not need to be compiled, you can run the game directly from your terminal. 

**Option 1: Using Interactive Mode (Easiest)**
1. Open your terminal or command prompt.
2. Navigate to the folder containing your project.
3. Run the file in Python's interactive mode (assuming your file is named `orbito.py`):
   ```bash
   python -i orbito.py
4.Start the game by typing the function with your desired parameters and pressing Enter:

    >>> orbito(3, "normal", "X")

# Orbito-n (portuguese)

## Descrição
O Orbito-n é uma adaptação digital baseada em terminal do dinâmico jogo de tabuleiro estratégico Orbito, escrito inteiramente em Python. Neste jogo, os jogadores posicionam suas peças no tabuleiro com o objetivo de criar uma linha contínua para vencer. No entanto, há um diferencial: após cada turno, as órbitas do tabuleiro giram, deslocando todas as peças! Este projeto apresenta dimensionamento dinâmico do tabuleiro, um modo local para dois jogadores e um oponente de IA com dois níveis de dificuldade.

## Pré-requisitos
Para rodar este jogo, você precisa ter o **Python 3** instalado no seu computador. Você pode baixá-lo em [python.org](https://www.python.org/).

## Como Jogar (Parâmetros)
A função principal para iniciar o jogo é `orbito(n, modo, jog)`. Você pode personalizar sua partida usando os seguintes parâmetros:

* **`n` (int):** O número de órbitas no tabuleiro. Escolha um número entre `2` e `5`. O tamanho do tabuleiro será `2*n x 2*n`.
* **`modo` (str):** O modo de jogo. 
  * `"facil"`: Jogar contra uma IA de nível fácil.
  * `"normal"`: Jogar contra uma IA de nível padrão.
  * `"2jogadores"`: Modo local para 2 jogadores.
* **`jog` (str):** A peça que o jogador inicial usará. 
  * `'X'`: Peças pretas.
  * `'O'`: Peças brancas.

## Como Executar o Jogo
Como scripts Python não precisam ser compilados, você pode executar o jogo diretamente do seu terminal.

**Opção 1: Usando o Modo Interativo (Mais fácil)**
1. Abra o seu terminal ou prompt de comando.
2. Navegue até a pasta que contém o seu projeto.
3. Execute o arquivo no modo interativo do Python (assumindo que o nome do seu arquivo seja `orbito.py`):
   ```bash
   python -i orbito.py
4.Inicie o jogo digitando a função com os parâmetros desejados e pressionando Enter:

    >>> orbito(3, "normal", "X")
