// Terminal input and output functions, isolated here so that the rest of the game
// does not need to know anything about the operating system.

#ifndef TERMINAL_H
#define TERMINAL_H

#include <stdbool.h>
#include <stddef.h>

// Width of the separator lines (2 characters per square of the course).
#define LINE_WIDTH 62

void setup_terminal(void);
void clear_screen(void);
void pause_ms(int milliseconds);
void print_line(char character);

// Shows the prompt and reads a line from the keyboard, without the Enter and without spaces at the
// ends. Lines longer than the buffer are truncated. Returns false if the input ended (EOF).
bool read_line(const char* prompt, char* destination, size_t size);

// Shows the message and waits for the player to press Enter.
void wait_for_enter(const char* message);

// Converts a whole text into a number. Returns false if the text is not a valid integer.
bool text_to_int(const char* text, int* value);

// Copies source into destination, truncating if necessary and always ending with '\0'.
void copy_text(char* destination, size_t size, const char* source);

#endif
