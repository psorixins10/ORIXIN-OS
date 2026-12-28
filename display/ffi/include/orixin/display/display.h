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

#ifndef ORIXIN_LEMON_H
#define ORIXIN_LEMON_H

#include <stdint.h>

/*
 * C ABI of the Lemon display protocol.
 *
 * The functions declared here are implemented in Rust, in
 * rust/lemon/bridge. Keep this header and that crate in step.
 */

/* Protocol identification value, "LEMN". */
#define LEMON_MAGIC 0x4C454D4Eu

/**
 * Check that the Rust library is linked and callable.
 *
 * @return LEMON_MAGIC.
 */
uint32_t lemon_ping(void);

#endif /* ORIXIN_LEMON_H */
