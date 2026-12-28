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

/*!
 * Lemon wire format.
 *
 * Only the protocol magic exists so far. The message structures are
 * added in Step 2.
 */

#![no_std]

/** Protocol identification value, "LEMN". Must match lemon.h. */
pub const LEMON_MAGIC: u32 = 0x4C45_4D4E;
