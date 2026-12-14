// Types that represent a race player.

#ifndef PLAYER_H
#define PLAYER_H

#include <stdbool.h>

#define NAME_SIZE 20 // up to 19 characters + '\0'

// What changes during the game
typedef struct {
    int position;
    bool loses_turn;
    int moves;
} State;

// nested struct: the Player has a State inside it
typedef struct {
    char name[NAME_SIZE];
    State state;
} Player;

#endif
