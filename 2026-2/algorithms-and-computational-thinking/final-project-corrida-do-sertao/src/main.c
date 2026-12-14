// Corrida do Sertão: text-mode board game for 2 to 4 players.

#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#include "game.h"
#include "ranking.h"
#include "terminal.h"

typedef enum {
    OPTION_INVALID = -1,
    OPTION_EXIT = 0,
    OPTION_NEW_GAME = 1,
    OPTION_RANKING = 2,
} Option;

// Shows the menu and reads the choice. If the input ends (EOF), it is the same as exiting.
static Option choose_option(void) {
    char input[16];
    int number;

    clear_screen();
    printf("=== CORRIDA DO SERTÃO ===\n1 - New game\n2 - Ranking\n0 - Exit\n");
    if (!read_line("> ", input, sizeof input)) {
        return OPTION_EXIT;
    }
    if (!text_to_int(input, &number)) {
        return OPTION_INVALID;
    }
    return (Option)number;
}

int main(void) {
    setup_terminal();
    srand((unsigned)time(NULL));

    Option option;
    do {
        option = choose_option();
        clear_screen();

        switch (option) {
            case OPTION_NEW_GAME:
                new_game();
                break;
            case OPTION_RANKING:
                show_ranking();
                break;
            case OPTION_EXIT:
                break;
            default:
                printf("Invalid option.\n");
                break;
        }

        if (option != OPTION_EXIT) {
            wait_for_enter("\nPress Enter to return to the menu...");
        }
    } while (option != OPTION_EXIT);

    return EXIT_SUCCESS;
}
