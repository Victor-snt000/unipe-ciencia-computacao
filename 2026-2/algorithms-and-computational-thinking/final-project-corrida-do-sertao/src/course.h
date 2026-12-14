// The course is the track of squares that the players cross. It lives in a text file so that the
// squares can be changed without touching the code.

#ifndef COURSE_H
#define COURSE_H

#include "player.h"

#define COURSE_FILE "course.txt"

#define SQUARES 31                  // squares from 0 to 30
#define FINISH_SQUARE (SQUARES - 1) // position of the final square

// Symbols used in the course.txt file
#define SQUARE_NORMAL '*'
#define SQUARE_MANDACARU 'M'
#define SQUARE_SCORPION 'E'
#define SQUARE_SPRING 'F'
#define SQUARE_SNAKE 'C'
#define SQUARE_FINISH 'G'
#define VALID_SQUARES "*MEFCG"

typedef enum {
    COURSE_OK,
    COURSE_MISSING_FILE,
    COURSE_INVALID,
} CourseStatus;

// Reads the course from the file. It must have exactly SQUARES valid symbols,
// with the final square (G) only in the last position.
CourseStatus load_course(const char* file, char course[SQUARES + 1]);

// Draws the track, the players' positions, the legend and the position table.
void draw_course(const char course[], const Player players[], int count);

#endif
