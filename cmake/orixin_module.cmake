# ORIXIN OS
# Copyright (c) 2026 ORIXIN OS Contributors
# SPDX-License-Identifier: Apache-2.0

# orixin_kernel_module(SOURCES <c files> [ASM <nasm files>])
# Registers a module's sources and its include/ directory with the kernel.
function(orixin_kernel_module)
    cmake_parse_arguments(M "" "" "SOURCES;ASM" ${ARGN})
    foreach(source IN LISTS M_SOURCES)
        set_property(GLOBAL APPEND PROPERTY ORIXIN_KERNEL_C_SOURCES
            "${CMAKE_CURRENT_SOURCE_DIR}/${source}")
    endforeach()
    foreach(source IN LISTS M_ASM)
        set_property(GLOBAL APPEND PROPERTY ORIXIN_KERNEL_ASM_SOURCES
            "${CMAKE_CURRENT_SOURCE_DIR}/${source}")
    endforeach()
    set_property(GLOBAL APPEND PROPERTY ORIXIN_KERNEL_INCLUDES
        "${CMAKE_CURRENT_SOURCE_DIR}/include")
endfunction()
