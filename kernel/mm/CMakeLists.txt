# ORIXIN OS
# Copyright (c) 2026 ORIXIN OS Contributors
# SPDX-License-Identifier: Apache-2.0

orixin_kernel_module(
    SOURCES
        src/memory_init.c
        src/pmm/buddy.c
        src/page.c
        src/memory_map_dump.c)
