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
 * Host test for the C ABI entry points.
 */

#[test]
fn ping_returns_protocol_magic()
{
    assert_eq!(orixin_display::orixin_display_ping(), orixin_display_protocol::ORIXIN_DISPLAY_MAGIC);
}
