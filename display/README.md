# Display protocol

Rust, `no_std`. `protocol/` holds wire constants; `ffi/` is the C interface (`orixin/display/display.h`) built as `liborixin_display.a`.

`protocol` depends on no other crate here; `ffi` may depend on the others. Planned, not started: message queue, surfaces, compositor. Needs rustup `nightly` with `rust-src`.

## Testing

`cargo +nightly host-test` in this folder. The boot test checks the C-to-Rust link.

## Limitations

Only a link check exists; there is no protocol yet. Keep `display.h` and `ffi/src/lib.rs` in step by hand.
