# ORIXIN OS
# x86-64 Operating System
#
# Copyright (c) 2026 ORIXIN OS Contributors
#
# Author:     Parav Sharma (PSOrixins)
# Contact:    psorixins@gmail.com
#
# Licensed under the Apache License, Version 2.0.
# See the LICENSE file in the project root for details.
#
# SPDX-License-Identifier: Apache-2.0
#
# Root CMake configuration for the ORIXIN OS UEFI bootloader,
# freestanding x86-64 kernel, diagnostic applications, and host tools.

cmake_minimum_required(VERSION 3.24)

# On native Windows, use Clang/LLD for the freestanding ELF kernel. The UEFI
# application is compiled separately with MinGW-w64 because it targets PE/COFF.
if(CMAKE_HOST_WIN32)
    set(CMAKE_SYSTEM_NAME Generic CACHE STRING "Freestanding ELF kernel target" FORCE)
    set(CMAKE_SYSTEM_PROCESSOR x86_64 CACHE STRING "Kernel architecture" FORCE)
    if(NOT DEFINED CMAKE_C_COMPILER)
        find_program(ORIXIN_CLANG_EXECUTABLE NAMES clang REQUIRED)
        set(CMAKE_C_COMPILER "${ORIXIN_CLANG_EXECUTABLE}" CACHE FILEPATH "Kernel C compiler")
    endif()
    if(NOT DEFINED CMAKE_C_COMPILER_TARGET)
        set(CMAKE_C_COMPILER_TARGET "x86_64-unknown-elf" CACHE STRING "Kernel compiler target")
    endif()
    set(CMAKE_TRY_COMPILE_TARGET_TYPE STATIC_LIBRARY)
endif()

project(ORIXIN_OS VERSION 0.1.0 LANGUAGES C)

set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)
set(CMAKE_C_EXTENSIONS ON)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

find_package(Python3 3.8 REQUIRED COMPONENTS Interpreter)

# ---------------------------------------------------------------------------
# Host tools and configurable paths
# ---------------------------------------------------------------------------

set(ORIXIN_BOOT_CC "x86_64-w64-mingw32-gcc" CACHE STRING
    "Compiler used for the PE/COFF UEFI bootloader")
set(ORIXIN_NASM "nasm" CACHE STRING "NASM executable")
set(ORIXIN_QEMU "" CACHE STRING "Optional QEMU executable override (otherwise use QEMU env var or PATH)")
set(ORIXIN_GDB "gdb" CACHE STRING "GDB executable")
set(ORIXIN_OVMF_CODE "" CACHE FILEPATH "Optional path to OVMF_CODE firmware")
set(ORIXIN_KERNEL_TARGET_FLAGS "" CACHE STRING
    "Additional kernel compiler/linker flags (normally empty; Windows uses CMAKE_C_COMPILER_TARGET)")
set(ORIXIN_KERNEL_LINKER_FLAGS "" CACHE STRING
    "Additional kernel linker flags")
set(ORIXIN_ESP_SIZE_MIB "64" CACHE STRING "Generated FAT32 ESP size in MiB")

if(IS_ABSOLUTE "${ORIXIN_BOOT_CC}")
    set(ORIXIN_BOOT_CC_PATH "${ORIXIN_BOOT_CC}")
else()
    find_program(ORIXIN_BOOT_CC_PATH NAMES "${ORIXIN_BOOT_CC}" NO_CACHE)
endif()
if(NOT ORIXIN_BOOT_CC_PATH)
    message(FATAL_ERROR
        "UEFI compiler '${ORIXIN_BOOT_CC}' was not found. Install MinGW-w64 or configure -DORIXIN_BOOT_CC=/path/to/compiler.")
endif()

if(IS_ABSOLUTE "${ORIXIN_NASM}")
    set(ORIXIN_NASM_PATH "${ORIXIN_NASM}")
else()
    find_program(ORIXIN_NASM_PATH NAMES "${ORIXIN_NASM}" NO_CACHE)
endif()
if(NOT ORIXIN_NASM_PATH)
    message(FATAL_ERROR
        "NASM '${ORIXIN_NASM}' was not found. Install NASM or configure -DORIXIN_NASM=/path/to/nasm.")
endif()

if(CMAKE_HOST_WIN32 AND CMAKE_C_COMPILER_ID STREQUAL "Clang")
    if(NOT ORIXIN_KERNEL_LINKER_FLAGS)
        set(ORIXIN_KERNEL_LINKER_FLAGS "-fuse-ld=lld")
    endif()
endif()
separate_arguments(ORIXIN_KERNEL_TARGET_FLAGS_LIST NATIVE_COMMAND
    "${ORIXIN_KERNEL_TARGET_FLAGS}")
separate_arguments(ORIXIN_KERNEL_LINKER_FLAGS_LIST NATIVE_COMMAND
    "${ORIXIN_KERNEL_LINKER_FLAGS}")

# All generated files live in the selected CMake build directory. This keeps
# source directories clean and allows independent build directories.
set(ORIXIN_ARTIFACT_DIR "${CMAKE_BINARY_DIR}/artifacts")
set(ORIXIN_BOOTLOADER_OUTPUT "${ORIXIN_ARTIFACT_DIR}/bootloader/BOOTX64.EFI")
set(ORIXIN_KERNEL_OUTPUT "${ORIXIN_ARTIFACT_DIR}/kernel/kernel.elf")
set(ORIXIN_ESP_IMAGE "${CMAKE_BINARY_DIR}/esp/esp.img")
set(ORIXIN_INSTALLER_OUTPUT "${ORIXIN_ARTIFACT_DIR}/installer/INSTALL.EFI")

set(ORIXIN_EFI_TEST_OUTPUT "${ORIXIN_ARTIFACT_DIR}/tests/efi/TEST.EFI")

# Flags shared by every UEFI application.
set(ORIXIN_UEFI_CFLAGS
    -std=gnu11 -fshort-wchar -ffreestanding -fno-stack-protector
    -Wall -Wextra -Wformat=2 -Wundef -Wstrict-prototypes
    "-I${CMAKE_SOURCE_DIR}/boot/protocol/include"
    "-I${CMAKE_SOURCE_DIR}/boot/uefi-api/include"
    "-I${CMAKE_SOURCE_DIR}/boot/uefi-loader/include")
set(ORIXIN_UEFI_LDFLAGS -nostdlib -Wl,--subsystem,10 -Wl,--entry,efi_main)

# Modules. display and drivers must come before kernel, which links them.
include(cmake/orixin_module.cmake)
add_subdirectory(boot/protocol)
set_property(GLOBAL APPEND PROPERTY ORIXIN_KERNEL_INCLUDES
    "${CMAKE_SOURCE_DIR}/boot/uefi-api/include")
add_subdirectory(boot/uefi-loader)
add_subdirectory(installer)
add_subdirectory(display)
add_subdirectory(drivers/serial)
add_subdirectory(drivers/pic)
add_subdirectory(drivers/pit)
add_subdirectory(drivers/ps2)
add_subdirectory(drivers/xhci)
add_subdirectory(kernel)

add_custom_target(efi-test-deploy
    COMMAND "${Python3_EXECUTABLE}" "${CMAKE_SOURCE_DIR}/tools/devtool/src/orixin.py"
        install-efi-test
        --efi-test "${ORIXIN_EFI_TEST_OUTPUT}"
        --esp-image "${ORIXIN_ESP_IMAGE}"
    DEPENDS esp efi-test
    WORKING_DIRECTORY "${CMAKE_SOURCE_DIR}"
    USES_TERMINAL
    COMMENT "Installing TEST.EFI into the ESP image")
add_custom_target(efi-test-run
    COMMAND "${CMAKE_COMMAND}" -E env ${_orixin_runtime_env}
        "${Python3_EXECUTABLE}" "${CMAKE_SOURCE_DIR}/tools/devtool/src/orixin.py" run
        --esp-image "${ORIXIN_ESP_IMAGE}"
    DEPENDS efi-test-deploy
    WORKING_DIRECTORY "${CMAKE_SOURCE_DIR}"
    USES_TERMINAL
    COMMENT "Launching QEMU with the standalone EFI test installed")

# ---------------------------------------------------------------------------
# Host-side validation, ESP image, QEMU, and GDB
# ---------------------------------------------------------------------------

set(_check_kernel_target_flags "${ORIXIN_KERNEL_TARGET_FLAGS}")
if(CMAKE_C_COMPILER_TARGET)
    string(APPEND _check_kernel_target_flags " --target=${CMAKE_C_COMPILER_TARGET}")
endif()
set(_check_c_env
    "BOOT_CC=${ORIXIN_BOOT_CC_PATH}"
    "KERNEL_CC=${CMAKE_C_COMPILER}"
    "KERNEL_TARGET_FLAGS=${_check_kernel_target_flags}")
add_custom_target(check-c
    COMMAND "${CMAKE_COMMAND}" -E env ${_check_c_env}
        "${Python3_EXECUTABLE}" "${CMAKE_SOURCE_DIR}/tools/quality/src/check_c_syntax.py"
    WORKING_DIRECTORY "${CMAKE_SOURCE_DIR}"
    USES_TERMINAL
    COMMENT "Checking kernel and UEFI C source syntax")

add_custom_command(
    OUTPUT "${ORIXIN_ESP_IMAGE}"
    COMMAND "${Python3_EXECUTABLE}" "${CMAKE_SOURCE_DIR}/tools/devtool/src/orixin.py" esp
        --bootloader "${ORIXIN_BOOTLOADER_OUTPUT}"
        --kernel "${ORIXIN_KERNEL_OUTPUT}"
        --esp-image "${ORIXIN_ESP_IMAGE}"
        --installer "${ORIXIN_INSTALLER_OUTPUT}"
        --size-mib "${ORIXIN_ESP_SIZE_MIB}"
    DEPENDS bootloader orixin_kernel installer
        "${ORIXIN_BOOTLOADER_OUTPUT}" "${ORIXIN_INSTALLER_OUTPUT}"
        "${CMAKE_SOURCE_DIR}/tools/devtool/src/orixin.py"
    COMMENT "Creating FAT32 EFI System Partition image"
    VERBATIM)
add_custom_target(esp DEPENDS "${ORIXIN_ESP_IMAGE}")

set(_orixin_runtime_env)
if(ORIXIN_QEMU)
    list(APPEND _orixin_runtime_env "QEMU=${ORIXIN_QEMU}")
endif()
if(ORIXIN_OVMF_CODE)
    list(APPEND _orixin_runtime_env "OVMF_CODE=${ORIXIN_OVMF_CODE}")
endif()

add_custom_target(run
    COMMAND "${CMAKE_COMMAND}" -E env ${_orixin_runtime_env}
        "${Python3_EXECUTABLE}" "${CMAKE_SOURCE_DIR}/tools/devtool/src/orixin.py" run
        --esp-image "${ORIXIN_ESP_IMAGE}"
    DEPENDS esp
    WORKING_DIRECTORY "${CMAKE_SOURCE_DIR}"
    USES_TERMINAL
    COMMENT "Launching ORIXIN OS in QEMU")

add_custom_target(debug
    COMMAND "${CMAKE_COMMAND}" -E env ${_orixin_runtime_env}
        "${Python3_EXECUTABLE}" "${CMAKE_SOURCE_DIR}/tools/devtool/src/orixin.py" debug
        --esp-image "${ORIXIN_ESP_IMAGE}"
    DEPENDS esp
    WORKING_DIRECTORY "${CMAKE_SOURCE_DIR}"
    USES_TERMINAL
    COMMENT "Launching ORIXIN OS in QEMU with GDB stub")

add_custom_target(debug-gdb
    COMMAND "${ORIXIN_GDB}" -x "${CMAKE_SOURCE_DIR}/tools/devtool/src/kernel.gdb"
        "${ORIXIN_KERNEL_OUTPUT}"
    DEPENDS orixin_kernel
    WORKING_DIRECTORY "${CMAKE_SOURCE_DIR}"
    USES_TERMINAL
    COMMENT "Connecting GDB to the QEMU remote stub")

add_custom_target(unit-test
    COMMAND "${Python3_EXECUTABLE}" "${CMAKE_SOURCE_DIR}/tools/quality/src/run_tests.py" --quick
    WORKING_DIRECTORY "${CMAKE_SOURCE_DIR}"
    USES_TERMINAL)
add_custom_target(boot-test
    COMMAND "${CMAKE_COMMAND}" -E env ${_orixin_runtime_env}
        "${Python3_EXECUTABLE}" "${CMAKE_SOURCE_DIR}/tests/integration/src/boot_test.py"
        --esp-image "${ORIXIN_ESP_IMAGE}"
    DEPENDS esp
    WORKING_DIRECTORY "${CMAKE_SOURCE_DIR}"
    USES_TERMINAL)

add_custom_target(help-orixin
    COMMAND "${CMAKE_COMMAND}" -E echo "ORIXIN OS CMake targets:"
    COMMAND "${CMAKE_COMMAND}" -E echo "  all             Build the UEFI bootloader and kernel (default)"
    COMMAND "${CMAKE_COMMAND}" -E echo "  bootloader      Build BOOTX64.EFI"
    COMMAND "${CMAKE_COMMAND}" -E echo "  kernel          Build kernel.elf"
    COMMAND "${CMAKE_COMMAND}" -E echo "  installer       Build INSTALL.EFI"
    COMMAND "${CMAKE_COMMAND}" -E echo "  esp             Create the FAT32 ESP image"
    COMMAND "${CMAKE_COMMAND}" -E echo "  run             Build and launch QEMU"
    COMMAND "${CMAKE_COMMAND}" -E echo "  debug           Launch QEMU paused with a GDB stub"
    COMMAND "${CMAKE_COMMAND}" -E echo "  debug-gdb       Attach GDB using tools/devtool/src/kernel.gdb"
    COMMAND "${CMAKE_COMMAND}" -E echo "  check-c         Run host-compiler syntax checks"
    COMMAND "${CMAKE_COMMAND}" -E echo "  unit-test       Run host unit and structure tests"
    COMMAND "${CMAKE_COMMAND}" -E echo "  boot-test       Boot in QEMU and check the kernel logs"
    COMMAND "${CMAKE_COMMAND}" -E echo "  efi-test        Build the chain-load test application"
    COMMAND "${CMAKE_COMMAND}" -E echo "  efi-test-deploy Install TEST.EFI into the generated ESP image"
    COMMAND "${CMAKE_COMMAND}" -E echo "  efi-test-run    Launch QEMU with TEST.EFI installed"
    COMMAND "${CMAKE_COMMAND}" -E echo "  clean           Remove generated build artifacts"
    VERBATIM)

message(STATUS "ORIXIN OS build configuration")
message(STATUS "  Generator:       ${CMAKE_GENERATOR}")
message(STATUS "  Kernel compiler: ${CMAKE_C_COMPILER}")
message(STATUS "  UEFI compiler:   ${ORIXIN_BOOT_CC_PATH}")
message(STATUS "  NASM:            ${ORIXIN_NASM_PATH}")
message(STATUS "  Build outputs:   ${ORIXIN_ARTIFACT_DIR}")