// Win ranking, stored in a text file with one winner name per line.

#ifndef RANKING_H
#define RANKING_H

#include <stdbool.h>

#define WINS_FILE "wins.txt"

// Appends a win to the file, without erasing the previous ones. Returns false on failure.
bool record_win(const char* name);

// Shows the players with the most wins.
void show_ranking(void);

#endif
