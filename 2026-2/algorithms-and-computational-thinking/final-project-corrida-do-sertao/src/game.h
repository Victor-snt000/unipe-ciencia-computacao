// Game rules: turns, square effects and a complete game.

#ifndef GAME_H
#define GAME_H

#include <stdbool.h>

#include "course.h"
#include "player.h"

#define MIN_PLAYERS 2
#define MAX_PLAYERS 4

// Does what the square where the player stopped says. Returns true if they roll again (spring).
bool apply_square(const char course[], Player* player);

// Runs a player's turn. Returns true if they reached the end of the course.
bool play_turn(const char course[], Player* player);

// Asks for the data, plays a whole game and records the winner in the ranking.
void new_game(void);

#endif
