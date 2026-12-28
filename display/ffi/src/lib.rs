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
 * C ABI of the ORIXIN display protocol.
 *
 * Every function the C kernel calls is exported from this crate and
 * declared in display/ffi/include/orixin/display/display.h. Keep the two in step.
 */

/*
 * no_std in the kernel. A host test build links std, because the
 * staticlib built there needs a panic handler too.
 */
#![cfg_attr(target_os = "none", no_std)]

use orixin_display_protocol::ORIXIN_DISPLAY_MAGIC;

/**
 * Check that the Rust library is linked and callable from C.
 *
 * @return The display protocol magic, so that the caller can confirm that
 *         the library agrees with orixin/display/display.h.
 */
#[unsafe(no_mangle)]
pub extern "C" fn orixin_display_ping() -> u32
{
    ORIXIN_DISPLAY_MAGIC
}

/**
 * Forward a Rust panic to the kernel's panic handler, which reports it on
 * the serial port and halts.
 *
 * Only built for the kernel target: host tests use the handler from std.
 */
#[cfg(target_os = "none")]
#[panic_handler]
fn display_panic(_info: &core::panic::PanicInfo) -> !
{
    unsafe extern "C" {
        /* kernel/core/src/panic/panic.c */
        #[link_name = "panic"]
        fn kernel_panic(message: *const core::ffi::c_char) -> !;
    }

    /* SAFETY: the message is a static NUL-terminated string. */
    unsafe { kernel_panic(c"Rust panic in display library".as_ptr()) }
}
