/*
 * SPDX-License-Identifier: Apache-2.0
 *
 * Host test for efi_main(). The boot flow, console and keyboard are fakes.
 */
#include <stdio.h>
#include <boot/boot_flow.h>
#include <console/console.h>
#include <input/keyboard.h>
#include <uefi/efi_system_table.h>

EFI_STATUS EFIAPI efi_main(EFI_HANDLE, EFI_SYSTEM_TABLE *);

static EFI_STATUS flow_result;
static UINT64 shown_status;
static int messages, resets, waits, reset_before_wait, failures;

#define CHECK(x) do { if (!(x)) { failures++; \
    printf("FAIL line %d: %s\n", __LINE__, #x); } } while (0)

EFI_STATUS BootFlowRun(EFI_HANDLE Image, EFI_SYSTEM_TABLE *Table)
{
    return flow_result;
}

EFI_STATUS ClearScreen(EFI_SYSTEM_TABLE *Table) { return EFI_SUCCESS; }
void Print(CHAR16 *Text, EFI_SYSTEM_TABLE *Table) { messages++; }
void PrintHex64(UINT64 Value, EFI_SYSTEM_TABLE *Table) { shown_status = Value; }

EFI_STATUS WaitForKey(EFI_SYSTEM_TABLE *Table)
{
    waits++;
    reset_before_wait = resets > 0;
    return EFI_SUCCESS;
}

static EFI_STATUS fake_reset(EFI_SIMPLE_TEXT_INPUT_PROTOCOL *This,
                             BOOLEAN Extended)
{
    resets++;
    return EFI_SUCCESS;
}

static EFI_STATUS run(EFI_STATUS Result, EFI_SYSTEM_TABLE *Table)
{
    flow_result = Result;
    shown_status = 0;
    messages = resets = waits = reset_before_wait = 0;
    return efi_main(NULL, Table);
}

int main(void)
{
    static EFI_BOOT_SERVICES Boot;
    static EFI_SIMPLE_TEXT_INPUT_PROTOCOL In;
    static EFI_SIMPLE_TEXT_OUTPUT_PROTOCOL Out;
    static EFI_SYSTEM_TABLE Table;

    In.Reset = fake_reset;
    Table.BootServices = &Boot;
    Table.ConIn = &In;
    Table.ConOut = &Out;

    /* Failure: show the status, drop old keys, wait, pass the status back. */
    CHECK(run(EFI_LOAD_ERROR, &Table) == EFI_LOAD_ERROR);
    CHECK(messages > 0 && shown_status == EFI_LOAD_ERROR);
    CHECK(waits == 1 && reset_before_wait);

    /* Success: say nothing and do not wait. */
    CHECK(run(EFI_SUCCESS, &Table) == EFI_SUCCESS);
    CHECK(messages == 0 && waits == 0);

    /* Missing tables: return the status without touching them. */
    CHECK(run(EFI_INVALID_PARAMETER, NULL) == EFI_INVALID_PARAMETER);
    Table.BootServices = NULL;
    CHECK(run(EFI_LOAD_ERROR, &Table) == EFI_LOAD_ERROR && waits == 0);
    Table.BootServices = &Boot;
    Table.ConIn = NULL;
    CHECK(run(EFI_LOAD_ERROR, &Table) == EFI_LOAD_ERROR && waits == 0);

    printf("efi_main: %d failure(s)\n", failures);
    return failures != 0;
}
