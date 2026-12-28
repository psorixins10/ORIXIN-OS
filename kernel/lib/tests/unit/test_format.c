/*
 * SPDX-License-Identifier: Apache-2.0
 *
 * Host unit test for the freestanding printf-style formatter.
 * UNIT-SOURCES: src/format.c
 */
#include <stdio.h>
#include <string.h>
#include <orixin/lib/format.h>

static int failures;

#define EXPECT(want, ...) do { \
    char got[64]; \
    orixin_snprintf(got, sizeof(got), __VA_ARGS__); \
    if (strcmp(got, want) != 0) { failures++; \
        printf("FAIL line %d: got \"%s\", want \"%s\"\n", \
               __LINE__, got, want); } } while (0)

int main(void)
{
    char small[4];

    EXPECT("-42", "%d", -42);
    EXPECT("4000000000", "%u", 4000000000u);
    EXPECT("beef BEEF", "%x %X", 0xbeefu, 0xbeefu);
    EXPECT("17", "%o", 15u);
    EXPECT("ok z %", "%s %c %%", "ok", 'z');
    EXPECT("   7|7   |007", "%4d|%-4d|%03d", 7, 7, 7);
    EXPECT("18446744073709551615", "%llu", 18446744073709551615ULL);
    EXPECT("  5", "%*d", 3, 5);

    /* Truncation stays terminated and reports the full length. */
    if (orixin_snprintf(small, sizeof(small), "%s", "abcdef") != 6 ||
        strcmp(small, "abc") != 0)
    {
        failures++;
        printf("FAIL: truncation\n");
    }

    printf("format: %d failure(s)\n", failures);
    return failures != 0;
}
