# ORIXIN OS
# Copyright (c) 2026 ORIXIN OS Contributors
# SPDX-License-Identifier: Apache-2.0

# Freestanding x86-64 ELF kernel. Each subdirectory is one module.
add_subdirectory(arch/x86_64)
add_subdirectory(core)
add_subdirectory(lib)
add_subdirectory(log)
add_subdirectory(console)
add_subdirectory(shell)
add_subdirectory(mm)

get_property(ORIXIN_KERNEL_C_SOURCES GLOBAL PROPERTY ORIXIN_KERNEL_C_SOURCES)
get_property(ORIXIN_KERNEL_ASM_SOURCES GLOBAL PROPERTY ORIXIN_KERNEL_ASM_SOURCES)
get_property(ORIXIN_KERNEL_INCLUDES GLOBAL PROPERTY ORIXIN_KERNEL_INCLUDES)
get_property(ORIXIN_DISPLAY_LIBRARY GLOBAL PROPERTY ORIXIN_DISPLAY_LIBRARY)

set(ORIXIN_KERNEL_ASM_OBJECTS)
foreach(path IN LISTS ORIXIN_KERNEL_ASM_SOURCES)
    file(RELATIVE_PATH source "${CMAKE_SOURCE_DIR}" "${path}")
    set(object "${CMAKE_BINARY_DIR}/obj/kernel/${source}.o")
    get_filename_component(object_dir "${object}" DIRECTORY)
    add_custom_command(
        OUTPUT "${object}"
        COMMAND "${CMAKE_COMMAND}" -E make_directory "${object_dir}"
        COMMAND "${ORIXIN_NASM_PATH}" -f elf64 "${CMAKE_SOURCE_DIR}/${source}" -o "${object}"
        DEPENDS "${CMAKE_SOURCE_DIR}/${source}"
        COMMENT "NASM ${source}"
        VERBATIM)
    list(APPEND ORIXIN_KERNEL_ASM_OBJECTS "${object}")
endforeach()

add_executable(orixin_kernel ${ORIXIN_KERNEL_C_SOURCES} ${ORIXIN_KERNEL_ASM_OBJECTS})
set_source_files_properties(${ORIXIN_KERNEL_ASM_OBJECTS} PROPERTIES
    GENERATED TRUE EXTERNAL_OBJECT TRUE)

target_include_directories(orixin_kernel PRIVATE ${ORIXIN_KERNEL_INCLUDES})

target_compile_options(orixin_kernel PRIVATE
    -g
    -Wall -Wextra -Wformat=2 -Wundef -Wstrict-prototypes
    -ffreestanding -fno-pie -fno-stack-protector -mno-red-zone
    ${ORIXIN_KERNEL_TARGET_FLAGS_LIST})

target_link_options(orixin_kernel PRIVATE
    -nostdlib -nodefaultlibs -nostartfiles -no-pie
    -Wl,-e,kernel_entry
    "-T${CMAKE_CURRENT_SOURCE_DIR}/core/linker.ld"
    ${ORIXIN_KERNEL_TARGET_FLAGS_LIST}
    ${ORIXIN_KERNEL_LINKER_FLAGS_LIST})

set_target_properties(orixin_kernel PROPERTIES
    OUTPUT_NAME kernel
    SUFFIX ".elf"
    RUNTIME_OUTPUT_DIRECTORY "${ORIXIN_ARTIFACT_DIR}/kernel"
    LINK_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/core/linker.ld")

add_dependencies(orixin_kernel orixin_display)
target_link_libraries(orixin_kernel PRIVATE "${ORIXIN_DISPLAY_LIBRARY}")
add_custom_target(kernel DEPENDS orixin_kernel)
