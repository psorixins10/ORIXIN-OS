# ORIXIN OS
# Copyright (c) 2026 ORIXIN OS Contributors
# SPDX-License-Identifier: Apache-2.0

# Display protocol (Rust), linked into the kernel as a static library.
set(ORIXIN_CARGO "cargo" CACHE STRING "Cargo executable")
set(ORIXIN_RUST_TOOLCHAIN "nightly" CACHE STRING
    "rustup toolchain for the Rust crates (empty: use cargo as it is)")

if(IS_ABSOLUTE "${ORIXIN_CARGO}")
    set(ORIXIN_CARGO_PATH "${ORIXIN_CARGO}")
else()
    find_program(ORIXIN_CARGO_PATH NAMES "${ORIXIN_CARGO}" NO_CACHE)
endif()
if(NOT ORIXIN_CARGO_PATH)
    message(FATAL_ERROR
        "Cargo '${ORIXIN_CARGO}' was not found. Install rustup or configure -DORIXIN_CARGO=/path/to/cargo.")
endif()

set(_orixin_cargo_toolchain)
if(ORIXIN_RUST_TOOLCHAIN)
    set(_orixin_cargo_toolchain "+${ORIXIN_RUST_TOOLCHAIN}")
endif()

set(ORIXIN_RUST_DIR "${CMAKE_CURRENT_SOURCE_DIR}")
set(ORIXIN_RUST_TARGET_DIR "${CMAKE_BINARY_DIR}/rust")
set(ORIXIN_DISPLAY_LIBRARY
    "${ORIXIN_RUST_TARGET_DIR}/x86_64-unknown-none/release/liborixin_display.a")

# This target always runs: cargo does its own dependency tracking, and the
# kernel is relinked only when liborixin_display.a actually changes. The working
# directory matters, because cargo finds display/.cargo/config.toml from it.
add_custom_target(orixin_display
    COMMAND "${ORIXIN_CARGO_PATH}" ${_orixin_cargo_toolchain}
        build --release --package orixin-display-ffi
        --target-dir "${ORIXIN_RUST_TARGET_DIR}"
    WORKING_DIRECTORY "${ORIXIN_RUST_DIR}"
    BYPRODUCTS "${ORIXIN_DISPLAY_LIBRARY}"
    COMMENT "Cargo building liborixin_display.a"
    USES_TERMINAL
    VERBATIM)

set_property(GLOBAL PROPERTY ORIXIN_DISPLAY_LIBRARY "${ORIXIN_DISPLAY_LIBRARY}")
set_property(GLOBAL APPEND PROPERTY ORIXIN_KERNEL_INCLUDES
    "${CMAKE_CURRENT_SOURCE_DIR}/ffi/include")
