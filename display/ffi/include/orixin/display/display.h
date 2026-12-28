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

#ifndef ORIXIN_DISPLAY_H
#define ORIXIN_DISPLAY_H

#include <stdint.h>

/*
 * C ABI of the ORIXIN display protocol.
 *
 * The functions declared here are implemented in Rust, in
 * display/ffi. Keep this header and that crate in step.
 */

/* Protocol identification value, "ODSP". */
#define ORIXIN_DISPLAY_MAGIC 0x4F445350u

/**
 * Check that the Rust library is linked and callable.
 *
 * @return ORIXIN_DISPLAY_MAGIC.
 */
uint32_t orixin_display_ping(void);

#endif /* ORIXIN_DISPLAY_H */
