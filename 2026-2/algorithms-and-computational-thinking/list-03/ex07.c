// Question 7
// Write a C program that defines a function called "to_uppercase", which receives a single
// character (char). The function must check whether the received character is a lowercase letter
// (between 'a' and 'z'). If it is, the function must subtract 32 from its value to convert it to
// uppercase (based on the ASCII table) and return it. Otherwise, it must return the letter itself
// unchanged. In main(), read a word from the user, go through the string with a loop and pass each
// letter through this function, updating the original string. Show the final word.

#include <stdio.h>
#include <stdlib.h>

#define WORD_SIZE 50

static char to_uppercase(char letter) {
    if (letter >= 'a' && letter <= 'z') {
        return (char)(letter - 32);
    }
    return letter;
}

int main(void) {
    char word[WORD_SIZE];

    printf("Enter a word: ");
    if (scanf("%49s", word) != 1) {
        fprintf(stderr, "Invalid input.\n");
        return EXIT_FAILURE;
    }

    for (int i = 0; word[i] != '\0'; i++) {
        word[i] = to_uppercase(word[i]);
    }

    printf("Final word: %s\n", word);
    return EXIT_SUCCESS;
}
