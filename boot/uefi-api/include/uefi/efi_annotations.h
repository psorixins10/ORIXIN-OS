/*
 * ORIXIN OS
 * x86-64 Operating System
 *
 * Copyright (c) 2026 ORIXIN OS Contributors
 *
 * Author:     Parav Sharma (PSOrixins)
 * Contact:    psorixins@gmail.com
 *
 * Licensed under the Apache License, Version 2.0.
 * See the LICENSE file in the project root for details.
 *
 * SPDX-License-Identifier: Apache-2.0
 */

#ifndef EFI_ANNOTATIONS_H
#define EFI_ANNOTATIONS_H

/*
 * UEFI parameter annotations.
 *
 * These macros document how function parameters are used.
 *
 * IN       indicates a parameter supplied by the caller.
 * OUT      indicates a parameter written by the function.
 * OPTIONAL indicates a parameter that may be NULL.
 * CONST    indicates data that must not be modified through
 *          the annotated reference.
 *
 * IN, OUT and OPTIONAL expand to nothing and only document intent.
 * CONST expands to const, which the compiler enforces.
 */

/*
 * UEFI calling convention.
 *
 * On x86-64, UEFI uses the Microsoft x64 calling convention. MinGW uses
 * it by default, but it is stated here so that the loader does not depend
 * on the compiler's default.
 */
#ifndef EFIAPI
#if defined(__x86_64__)
#define EFIAPI __attribute__((ms_abi))
#else
#error "EFIAPI: unsupported architecture"
#endif
#endif

#ifndef IN
#define IN
#endif

#ifndef OUT
#define OUT
#endif

#ifndef OPTIONAL
#define OPTIONAL
#endif

#ifndef CONST
#define CONST const
#endif

#endif