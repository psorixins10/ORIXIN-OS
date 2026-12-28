# ORIXIN OS
# Copyright (c) 2026 ORIXIN OS Contributors
# SPDX-License-Identifier: Apache-2.0

# ORIXIN OS installer: a UEFI application placed next to the bootloader.
file(GLOB_RECURSE sources CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/src/*.c")
add_custom_command(
    OUTPUT "${ORIXIN_INSTALLER_OUTPUT}"
    COMMAND "${CMAKE_COMMAND}" -E make_directory "${ORIXIN_ARTIFACT_DIR}/installer"
    COMMAND "${ORIXIN_BOOT_CC_PATH}" ${ORIXIN_UEFI_CFLAGS}
        "-I${CMAKE_CURRENT_SOURCE_DIR}/include"
        ${ORIXIN_UEFI_LDFLAGS} ${sources} -o "${ORIXIN_INSTALLER_OUTPUT}"
    DEPENDS ${sources} "${CMAKE_CURRENT_SOURCE_DIR}/include/installer.h"
    COMMENT "Building ORIXIN OS installer (INSTALL.EFI)"
    VERBATIM)
add_custom_target(installer ALL DEPENDS "${ORIXIN_INSTALLER_OUTPUT}")
