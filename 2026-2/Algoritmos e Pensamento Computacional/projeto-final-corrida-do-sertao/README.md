# Corrida do Sertão

Jogo de tabuleiro no terminal, em C, para 2 a 4 jogadores. Projeto final em grupo
de Algoritmos e Pensamento Computacional (UNIPÊ), a partir do
[repositório original](https://github.com/Julio-Rafael/Corrida-do-Sertao) de Julio Rafael
e revisado depois da entrega.

## Como jogar

```sh
make run
```

Sem `make`:

```sh
gcc -std=c11 -Wall -Wextra -o corrida src/*.c
./corrida
```

Execute a partir desta pasta.

## Casas

- `*` normal
- `M` mandacaru: avança 2
- `E` escorpião: volta 3
- `F` fonte: joga de novo
- `C` cobra: perde uma rodada
- `G` chegada

O percurso fica em `percurso.txt`: uma linha com 31 casas e o `G` só no final.

## Integrantes

- Aldo Baltar Viana Neto
- Fábio Nicolas Silva
- Julio Rafael Quirino Nunes
- Luiz Ferreira dos Santos Neto
- Victor Gabriel Alves Guedes dos Santos
