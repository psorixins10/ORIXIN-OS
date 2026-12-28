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
 * Display protocol wire format.
 *
 * Only the protocol magic exists so far. The message structures are
 * added in Step 2.
 */

#![no_std]

/** Protocol identification value, "ODSP". Must match orixin/display/display.h. */
pub const ORIXIN_DISPLAY_MAGIC: u32 = 0x4F44_5350;
