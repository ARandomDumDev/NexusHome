<p align="center"><img src="assets/icon.png" width="160" alt="NexusHome icon"></p>

# NexusHome
**by NexusStudios.** Furniture and decorations for vanilla Minecraft clients. Requires NexusBridge 0.3.2.

In oak, spruce and dark oak: stool, chair, bench, small table, dining table, bookshelf, picture frame and
decorative clock. Plus lantern, floor lamp, potted plant and rug.

Get pieces from `/nexusmenu`. Sit with an empty hand, sneak to stand, punch to pick up.

## Build
    rustup target add wasm32-unknown-unknown
    cargo build --release

The NexusBridge SDK is included in `core/` and `sdk/`.
Edit `generate.py` and run it to change the furniture.
