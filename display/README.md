# rust

Kernel components written in `#![no_std]` Rust.

## Layout

    rust/
    ├── Cargo.toml              workspace
    ├── .cargo/config.toml      target, build-std, code model
    ├── rustfmt.toml            brace style matching the C sources
    ├── include/lemon.h         C ABI header
    └── lemon/                  Lemon display protocol
        ├── bridge/{src,tests}      C ABI, builds liblemon.a
        ├── protocol/{src,tests}    wire format
        ├── queue/{src,tests}       message ring
        ├── surface/{src,tests}     client surfaces
        └── compositor/{src,tests}  composition and input routing

A new module is a new directory with its own `Cargo.toml`, `src/` and
`tests/`, added to `members` in `rust/Cargo.toml`.

`protocol` depends on no other Lemon crate. `queue` and `surface` may
depend on `protocol`, `compositor` on those three, and `bridge` on all of
them.

## Build

The normal CMake build runs cargo and links `liblemon.a` into the kernel.
It needs a rustup `nightly` toolchain with `rust-src` and the
`x86_64-unknown-none` target.

## Test

Host unit tests (x86-64 Linux), run from inside `rust/`:

    cargo +nightly host-test

## Status

Step 1 only: `lemon_ping()` proves that C can call Rust.

AI disclosure (per AIPOLICY): the files under `rust/` were written with
Claude (Anthropic); needs human review.
