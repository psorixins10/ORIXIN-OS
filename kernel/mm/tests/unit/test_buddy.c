/*
 * SPDX-License-Identifier: Apache-2.0
 *
 * Host unit test for the buddy allocator's initialization rules.
 * UNIT-SOURCES: src/pmm/buddy.c
 */
#include <stdio.h>
#include <orixin/mm/pmm/buddy.h>

static int failures;

#define CHECK(x) do { if (!(x)) { failures++; \
    printf("FAIL line %d: %s\n", __LINE__, #x); } } while (0)

#define MIB (1024ULL * 1024ULL)

static ORIXIN_BUDDY_STATS stats_after(orixin_phys_addr_t base, uint64_t length)
{
    ORIXIN_BUDDY_STATS stats;

    orixin_buddy_reset();
    orixin_buddy_add_region(base, length);
    orixin_buddy_get_stats(&stats);
    return stats;
}

int main(void)
{
    ORIXIN_BUDDY_STATS s = stats_after(4 * MIB, 4 * MIB);
    CHECK(s.total_pages == 1024 && s.free_pages == 1024);
    CHECK(s.free_blocks[10] == 1);

    /* Blocks must be aligned to their own size. */
    s = stats_after(2 * MIB, 4 * MIB);
    CHECK(s.free_blocks[9] == 2 && s.free_blocks[10] == 0);

    /* Memory below 1 MiB and at or above 4 GiB is never used. */
    CHECK(stats_after(0, MIB).total_pages == 0);
    CHECK(stats_after(0, 2 * MIB).total_pages == 256);
    CHECK(stats_after(4096 * MIB, MIB).total_pages == 0);

    /* Only whole pages inside an unaligned region count. */
    CHECK(stats_after(MIB + 1, 3 * 4096).total_pages == 2);

    /* Registering the same region twice must not count it twice. */
    orixin_buddy_reset();
    orixin_buddy_add_region(4 * MIB, 4 * MIB);
    orixin_buddy_add_region(4 * MIB, 4 * MIB);
    orixin_buddy_get_stats(&s);
    CHECK(s.total_pages == 1024);

    orixin_buddy_get_stats(NULL);

    printf("buddy: %d failure(s)\n", failures);
    return failures != 0;
}
