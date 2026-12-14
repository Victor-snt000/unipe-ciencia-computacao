// nanosleep is part of POSIX, so it needs to be enabled with -std=c11
#define _POSIX_C_SOURCE 200809L

#include "terminal.h"

#include <ctype.h>
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#ifdef _WIN32
#include <windows.h>
#endif

void setup_terminal(void) {
#ifdef _WIN32
    // Makes the Windows console display accents correctly
    SetConsoleOutputCP(CP_UTF8);
#endif
}

void clear_screen(void) {
#ifdef _WIN32
    const char* command = "cls";
#else
    const char* command = "clear";
#endif
    if (system(command) != 0) {
        printf("\n\n"); // with no way to clear, at least separate the screens
    }
}

void pause_ms(int milliseconds) {
    if (milliseconds <= 0) {
        return;
    }
#ifdef _WIN32
    Sleep((DWORD)milliseconds);
#else
    struct timespec delay = {.tv_sec = milliseconds / 1000,
                             .tv_nsec = (long)(milliseconds % 1000) * 1000000L};
    nanosleep(&delay, NULL);
#endif
}

void print_line(char character) {
    for (int i = 0; i < LINE_WIDTH; i++) {
        putchar(character);
    }
    putchar('\n');
}

static void trim_spaces(char* text) {
    size_t start = strspn(text, " \t");
    size_t end = strlen(text);

    while (end > start && (text[end - 1] == ' ' || text[end - 1] == '\t')) {
        end--;
    }
    memmove(text, text + start, end - start);
    text[end - start] = '\0';
}

bool read_line(const char* prompt, char* destination, size_t size) {
    if (prompt != NULL) {
        printf("%s", prompt);
        fflush(stdout);
    }
    if (fgets(destination, (int)size, stdin) == NULL) {
        return false;
    }

    size_t line_end = strcspn(destination, "\r\n");
    if (destination[line_end] == '\0') {
        // The line did not fit in the buffer: discard the rest so it does not leak into the next
        // read
        int character;
        while ((character = getchar()) != '\n' && character != EOF) {
        }
    }
    destination[line_end] = '\0';
    trim_spaces(destination);
    return true;
}

void wait_for_enter(const char* message) {
    char discard[8];
    read_line(message, discard, sizeof discard);
}

bool text_to_int(const char* text, int* value) {
    char* end;

    errno = 0;
    long number = strtol(text, &end, 10);
    if (end == text || errno == ERANGE || number < INT_MIN || number > INT_MAX) {
        return false;
    }
    while (isspace((unsigned char)*end)) {
        end++;
    }
    if (*end != '\0') {
        return false;
    }
    *value = (int)number;
    return true;
}

void copy_text(char* destination, size_t size, const char* source) {
    size_t length = strlen(source);

    if (length >= size) {
        length = size - 1;
    }
    memcpy(destination, source, length);
    destination[length] = '\0';
}
