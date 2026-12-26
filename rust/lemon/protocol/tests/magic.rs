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
 * Host test for the protocol constants.
 */

use lemon_protocol::LEMON_MAGIC;

#[test]
fn magic_spells_lemn()
{
    assert_eq!(&LEMON_MAGIC.to_be_bytes(), b"LEMN");
}
