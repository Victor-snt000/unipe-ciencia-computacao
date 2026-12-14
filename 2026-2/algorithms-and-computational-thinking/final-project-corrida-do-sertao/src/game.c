#include "game.h"

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "ranking.h"
#include "terminal.h"

#define DIE_FACES 6
#define MANDACARU_ADVANCE 2
#define SCORPION_RETREAT 3

// Time that each turn's result stays on screen before being cleared
#ifndef TURN_PAUSE_MS
#define TURN_PAUSE_MS 3000
#endif

static int roll_die(void) {
    return rand() % DIE_FACES + 1;
}

// Moves forward (or back, with a negative value) without leaving the course
static void move_player(Player* player, int squares) {
    int destination = player->state.position + squares;

    if (destination > FINISH_SQUARE) {
        destination = FINISH_SQUARE;
    }
    if (destination < 0) {
        destination = 0;
    }
    player->state.position = destination;
}

static bool has_arrived(const Player* player) {
    return player->state.position == FINISH_SQUARE;
}

bool apply_square(const char course[], Player* player) {
    switch (course[player->state.position]) {
        case SQUARE_MANDACARU:
            printf("  >>> Mandacaru! You advance %d squares.\n", MANDACARU_ADVANCE);
            move_player(player, MANDACARU_ADVANCE);
            break;
        case SQUARE_SCORPION:
            printf("  >>> Scorpion! You go back %d squares.\n", SCORPION_RETREAT);
            move_player(player, -SCORPION_RETREAT);
            break;
        case SQUARE_SPRING:
            printf("  >>> Water spring! You roll again.\n");
            return true;
        case SQUARE_SNAKE:
            printf("  >>> Snake! You lose the next round.\n");
            player->state.loses_turn = true;
            break;
        default:
            break;
    }
    return false;
}

bool play_turn(const char course[], Player* player) {
    if (player->state.loses_turn) {
        printf("\n");
        print_line('=');
        printf("  >>> %s is recovering from the snake and loses a turn.\n", player->name);
        print_line('=');
        player->state.loses_turn = false;
        return false;
    }

    char invitation[NAME_SIZE + 48];
    snprintf(invitation, sizeof invitation, "%s's turn - press Enter to roll the die...",
             player->name);

    // Repeats while landing on the spring, which gives the right to roll the die again
    bool rolls_again;
    do {
        wait_for_enter(invitation);

        int die = roll_die();
        int origin = player->state.position;
        player->state.moves++;
        move_player(player, die);

        // Everything that happened in the move stays between the = lines
        printf("\n");
        print_line('=');
        printf("  >>> %s rolled %d on the die!\n", player->name, die);
        printf("  >>> Moved from square %d to square %d\n", origin, player->state.position);

        if (has_arrived(player)) {
            print_line('=');
            return true;
        }

        int before_square = player->state.position;
        rolls_again = apply_square(course, player);
        if (player->state.position != before_square) {
            printf("  >>> Now %s is on square %d\n", player->name, player->state.position);
        }
        print_line('=');

        if (has_arrived(player)) {
            return true;
        }
    } while (rolls_again);

    return false;
}

static bool load_game_course(char course[SQUARES + 1]) {
    switch (load_course(COURSE_FILE, course)) {
        case COURSE_OK:
            return true;
        case COURSE_MISSING_FILE:
            printf("Error: file %s not found. Run the game from its folder.\n", COURSE_FILE);
            break;
        case COURSE_INVALID:
            printf("Error: %s must have one line with %d squares (%s), "
                   "with the G only at the end.\n",
                   COURSE_FILE, SQUARES, VALID_SQUARES);
            break;
    }
    return false;
}

// Returns the number of players, or 0 if the input ended
static int ask_player_count(void) {
    char prompt[48];
    char input[16];
    int count;

    snprintf(prompt, sizeof prompt, "How many players (%d to %d)? ", MIN_PLAYERS, MAX_PLAYERS);
    while (true) {
        if (!read_line(prompt, input, sizeof input)) {
            return 0;
        }
        if (text_to_int(input, &count) && count >= MIN_PLAYERS && count <= MAX_PLAYERS) {
            return count;
        }
        printf("Enter a number between %d and %d.\n", MIN_PLAYERS, MAX_PLAYERS);
    }
}

static bool name_in_use(const Player players[], int registered, const char* name) {
    for (int i = 0; i < registered; i++) {
        if (strcmp(players[i].name, name) == 0) {
            return true;
        }
    }
    return false;
}

// Returns false if the input ended before registering everyone
static bool register_players(Player players[], int count) {
    for (int i = 0; i < count; i++) {
        char prompt[48];
        char name[NAME_SIZE];

        snprintf(prompt, sizeof prompt, "Player %d name: ", i + 1);
        while (true) {
            if (!read_line(prompt, name, sizeof name)) {
                return false;
            }
            if (name[0] == '\0') {
                printf("The name cannot be empty.\n");
            } else if (name_in_use(players, i, name)) {
                printf("A player with that name already exists.\n");
            } else {
                break;
            }
        }
        copy_text(players[i].name, NAME_SIZE, name);
        players[i].state = (State){.position = 0, .loses_turn = false, .moves = 0};
    }
    return true;
}

// Alternates turns until someone arrives. Returns the winner's index, or -1 if the input
// ended in the middle of the game (for example, with Ctrl+D) and it had to be abandoned.
static int run_game(const char course[], Player players[], int count) {
    for (int turn = 0;; turn = (turn + 1) % count) {
        clear_screen();
        draw_course(course, players, count);

        bool won = play_turn(course, &players[turn]);
        pause_ms(TURN_PAUSE_MS); // leaves the result on screen before clearing
        if (feof(stdin)) {
            return -1;
        }
        if (won) {
            return turn;
        }
    }
}

static void announce_winner(const char course[], const Player players[], int count,
                            const Player* winner) {
    clear_screen();
    draw_course(course, players, count);
    printf("\n");
    print_line('=');
    printf("  *** %s crossed the sertão and won in %d moves! ***\n", winner->name,
           winner->state.moves);
    print_line('=');
}

void new_game(void) {
    char course[SQUARES + 1];
    Player players[MAX_PLAYERS];

    if (!load_game_course(course)) {
        return;
    }

    int count = ask_player_count();
    if (count == 0 || !register_players(players, count)) {
        return;
    }

    int winner_index = run_game(course, players, count);
    if (winner_index < 0) {
        return;
    }

    const Player* winner = &players[winner_index];
    announce_winner(course, players, count, winner);
    if (!record_win(winner->name)) {
        printf("Warning: could not save the win to %s.\n", WINS_FILE);
    }
}
