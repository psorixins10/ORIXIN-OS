# ORIXIN OS
# Copyright (c) 2026 ORIXIN OS Contributors
# SPDX-License-Identifier: Apache-2.0

# UEFI bootloader: a PE/COFF application built with MinGW-w64.
file(GLOB_RECURSE ORIXIN_BOOTLOADER_SOURCES CONFIGURE_DEPENDS
    "${CMAKE_CURRENT_SOURCE_DIR}/src/*.c")

set(ORIXIN_BOOTLOADER_OBJECTS)
foreach(source IN LISTS ORIXIN_BOOTLOADER_SOURCES)
    file(RELATIVE_PATH relative_source "${CMAKE_CURRENT_SOURCE_DIR}/src" "${source}")
    set(object "${CMAKE_BINARY_DIR}/obj/bootloader/${relative_source}.o")
    set(depfile "${object}.d")
    get_filename_component(object_dir "${object}" DIRECTORY)

    add_custom_command(
        OUTPUT "${object}"
        COMMAND "${CMAKE_COMMAND}" -E make_directory "${object_dir}"
        COMMAND "${ORIXIN_BOOT_CC_PATH}" ${ORIXIN_UEFI_CFLAGS}
            "-I${CMAKE_CURRENT_SOURCE_DIR}/include"
            -MMD -MP -MF "${depfile}"
            -c "${source}" -o "${object}"
        DEPENDS "${source}"
        DEPFILE "${depfile}"
        COMMENT "UEFI CC ${relative_source}"
        VERBATIM)
    list(APPEND ORIXIN_BOOTLOADER_OBJECTS "${object}")
endforeach()

add_custom_command(
    OUTPUT "${ORIXIN_BOOTLOADER_OUTPUT}"
    COMMAND "${CMAKE_COMMAND}" -E make_directory "${ORIXIN_ARTIFACT_DIR}/bootloader"
    COMMAND "${ORIXIN_BOOT_CC_PATH}" ${ORIXIN_UEFI_LDFLAGS}
        ${ORIXIN_BOOTLOADER_OBJECTS} -o "${ORIXIN_BOOTLOADER_OUTPUT}"
    DEPENDS ${ORIXIN_BOOTLOADER_OBJECTS}
    COMMENT "Linking UEFI bootloader"
    VERBATIM)
add_custom_target(bootloader ALL DEPENDS "${ORIXIN_BOOTLOADER_OUTPUT}")

# Standalone application used to test chain-loading from the boot menu.
set(test_source "${CMAKE_CURRENT_SOURCE_DIR}/tests/chainload/test_app.c")
add_custom_command(
    OUTPUT "${ORIXIN_EFI_TEST_OUTPUT}"
    COMMAND "${CMAKE_COMMAND}" -E make_directory "${ORIXIN_ARTIFACT_DIR}/tests/efi"
    COMMAND "${ORIXIN_BOOT_CC_PATH}" ${ORIXIN_UEFI_CFLAGS} ${ORIXIN_UEFI_LDFLAGS}
        "${test_source}" -o "${ORIXIN_EFI_TEST_OUTPUT}"
    DEPENDS "${test_source}"
    COMMENT "Building standalone UEFI test application"
    VERBATIM)
add_custom_target(efi-test DEPENDS "${ORIXIN_EFI_TEST_OUTPUT}")
