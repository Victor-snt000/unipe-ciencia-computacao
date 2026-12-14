#include "ranking.h"

#include <stdio.h>
#include <string.h>

#include "player.h"
#include "terminal.h"

#define MAX_RANKING 100 // different names considered (the others are ignored)
#define TOP_SIZE 5      // how many appear on screen
#define LINE_SIZE 128

typedef struct {
    char name[NAME_SIZE];
    int wins;
} Record;

bool record_win(const char* name) {
    FILE* f = fopen(WINS_FILE, "a"); // "a" so the old wins are not erased
    if (f == NULL) {
        return false;
    }
    fprintf(f, "%s\n", name);
    return fclose(f) == 0;
}

// Each line of the file is a win: if the name is already in the list add 1, otherwise it enters
// with 1.
static int count_wins(FILE* f, Record list[]) {
    char line[LINE_SIZE];
    int total = 0;

    while (fgets(line, sizeof line, f) != NULL) {
        line[strcspn(line, "\r\n")] = '\0';
        if (line[0] == '\0') {
            continue;
        }

        char name[NAME_SIZE];
        copy_text(name, sizeof name, line);

        int index = 0;
        while (index < total && strcmp(list[index].name, name) != 0) {
            index++;
        }
        if (index < total) {
            list[index].wins++;
        } else if (total < MAX_RANKING) {
            copy_text(list[total].name, NAME_SIZE, name);
            list[total].wins = 1;
            total++;
        }
    }
    return total;
}

// Bubble sort: whoever has more wins stays on top (ties keep the order of arrival).
static void sort_by_wins(Record list[], int total) {
    for (int pass = 0; pass < total - 1; pass++) {
        for (int i = 0; i < total - 1 - pass; i++) {
            if (list[i].wins < list[i + 1].wins) {
                Record temp = list[i];
                list[i] = list[i + 1];
                list[i + 1] = temp;
            }
        }
    }
}

void show_ranking(void) {
    printf("\n=== WIN RANKING ===\n");

    FILE* f = fopen(WINS_FILE, "r");
    if (f == NULL) {
        printf("Nobody has won yet. Head to the sertão!\n");
        return;
    }

    Record list[MAX_RANKING];
    int total = count_wins(f, list);
    fclose(f);

    if (total == 0) {
        printf("Nobody has won yet. Head to the sertão!\n");
        return;
    }

    sort_by_wins(list, total);
    for (int i = 0; i < total && i < TOP_SIZE; i++) {
        printf("%d. %s - %d win(s)\n", i + 1, list[i].name, list[i].wins);
    }
}
