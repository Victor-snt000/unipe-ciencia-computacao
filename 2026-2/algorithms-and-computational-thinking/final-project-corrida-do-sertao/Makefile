CC ?= gcc
CFLAGS = -std=c11 -Wall -Wextra -pedantic -O2
SOURCES = $(wildcard src/*.c)
HEADERS = $(wildcard src/*.h)

race: $(SOURCES) $(HEADERS)
	$(CC) $(CFLAGS) -o $@ $(SOURCES)

run: race
	./race

clean:
	rm -f race race.exe

.PHONY: run clean
