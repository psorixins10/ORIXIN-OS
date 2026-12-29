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

#include <boot/boot_flow.h>
#include <console/console.h>
#include <input/keyboard.h>
#include <uefi/efi_system_table.h>

EFI_STATUS EFIAPI
efi_main(
    EFI_HANDLE ImageHandle,
    EFI_SYSTEM_TABLE *SystemTable
)
{
    const EFI_STATUS Status = BootFlowRun(ImageHandle, SystemTable);

    /* Report only if the tables needed to print and wait really exist. */
    if (Status != EFI_SUCCESS && SystemTable != NULL &&
        SystemTable->BootServices != NULL &&
        SystemTable->ConIn != NULL && SystemTable->ConOut != NULL) {
        ClearScreen(SystemTable);
        Print(L"ORIXIN boot failed. Status: ", SystemTable);
        PrintHex64(Status, SystemTable);
        Print(L"\r\nPress any key to return to the firmware.\r\n", SystemTable);

        /* Drop keys typed earlier, so the message is not skipped. */
        SystemTable->ConIn->Reset(SystemTable->ConIn, FALSE);
        WaitForKey(SystemTable);
    }

    return Status;
}
