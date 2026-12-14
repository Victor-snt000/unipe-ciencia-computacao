#include "course.h"

#include <stdio.h>
#include <string.h>

#include "terminal.h"

#define LINE_SIZE 128

static bool course_is_valid(const char* line) {
    if (strlen(line) != SQUARES) {
        return false;
    }
    for (int i = 0; i < SQUARES; i++) {
        bool valid_symbol = strchr(VALID_SQUARES, line[i]) != NULL;
        bool is_finish = line[i] == SQUARE_FINISH;
        if (!valid_symbol || is_finish != (i == FINISH_SQUARE)) {
            return false;
        }
    }
    return true;
}

CourseStatus load_course(const char* file, char course[SQUARES + 1]) {
    FILE* f = fopen(file, "r");
    if (f == NULL) {
        return COURSE_MISSING_FILE;
    }

    char line[LINE_SIZE];
    char* result = fgets(line, sizeof line, f);
    fclose(f);
    if (result == NULL) {
        return COURSE_INVALID;
    }
    line[strcspn(line, "\r\n")] = '\0';

    // Some Windows editors write a marker (BOM) at the start of the file
    const char* start = line;
    if (strncmp(start, "\xEF\xBB\xBF", 3) == 0) {
        start += 3;
    }

    if (!course_is_valid(start)) {
        return COURSE_INVALID;
    }
    copy_text(course, SQUARES + 1, start);
    return COURSE_OK;
}

static void print_legend(void) {
    printf("Legend:\n");
    printf("  %c  normal square\n", SQUARE_NORMAL);
    printf("  %c  mandacaru (advance 2)\n", SQUARE_MANDACARU);
    printf("  %c  scorpion (go back 3)\n", SQUARE_SCORPION);
    printf("  %c  spring (roll again)\n", SQUARE_SPRING);
    printf("  %c  snake (lose a turn)\n", SQUARE_SNAKE);
    printf("  #  finish\n\n");
}

void draw_course(const char course[], const Player players[], int count) {
    printf("\n");
    print_line('-');

    // Track: each square takes 2 columns. The finish appears as '#'.
    for (int i = 0; i < SQUARES; i++) {
        printf("%c ", course[i] == SQUARE_FINISH ? '#' : course[i]);
    }
    printf("\n");

    // One line per player, with their number right below the square they are on.
    // This way players on the same square do not hide each other.
    for (int k = 0; k < count; k++) {
        printf("%*s%d\n", players[k].state.position * 2, "", k + 1);
    }

    print_line('-');
    printf("\n");
    print_legend();

    print_line('=');
    for (int k = 0; k < count; k++) {
        printf("Player %d (%s): square %d\n", k + 1, players[k].name, players[k].state.position);
    }
    print_line('=');
}
