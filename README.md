# Slint Rust Template

A template for a Rust application that's using [Slint](https://slint.rs/) for the user interface.

## About

This template helps you get started developing a Rust application with Slint as toolkit
for the user interface. It demonstrates the integration between the `.slint` UI markup and
Rust code, how to react to callbacks, get and set properties, and use basic widgets.

## Usage

1. Install Rust by following its [getting-started guide](https://www.rust-lang.org/learn/get-started).
   Once this is done, you should have the `rustc` compiler and the `cargo` build system installed in your `PATH`.
2. Download and extract the [ZIP archive of this repository](https://github.com/slint-ui/slint-rust-template/archive/refs/heads/main.zip).
3. Rename the extracted directory and change into it:
    ```
    mv slint-rust-template-main my-project
    cd my-project    
    ```
4. Build with `cargo`:
    ```
    cargo build
    ```
5. Run the application binary:
    ```
    cargo run
    ```

## Change the UI Without a Rebuild

```
cargo live
```

This runs the application with [live preview](https://docs.slint.dev/latest/docs/slint/guide/tooling/live-preview/).
Save a `.slint` file, and the running application shows the change.
It keeps its state, and Rust doesn't compile the UI again.

Run `cargo live` again after you change Rust code, or rename a property or callback that the Rust code uses.
Use `cargo run` and `cargo build` for everything else, such as tests and releases.

If changes in a large UI take seconds to show, use this instead:

```
cargo live-fast
```

It optimizes the dependencies, so changes show faster.
The first build takes about two minutes instead of one.
You can switch between the two commands at any time.

To also make `cargo build` faster after a change, add this to `Cargo.toml`:

```toml
[profile.dev.package."*"]
opt-level = 1
```

## Editor

We recommend using an IDE for development, along with our [LSP-based IDE integration for `.slint` files](https://github.com/slint-ui/slint/blob/master/tools/lsp/README.md). You can also load this project directly in [Visual Studio Code](https://code.visualstudio.com) and install our [Slint extension](https://marketplace.visualstudio.com/items?itemName=Slint.slint).

## Next Steps

We hope that this template helps you get started, and that you enjoy exploring making user interfaces with Slint. To learn more
about the Slint APIs and the `.slint` markup language, check out our [online documentation](https://slint.dev/docs).

Don't forget to edit this readme to replace it by yours, and edit the `name =` field in `Cargo.toml` to match the name of your
project.
