This is a tracking page for Wayland support. Initial work is done, but there's a lot left.

Feel free to add to the list or update status of the features.

# Features

- [x] `wlr-layer-shell` support
- [ ] `xdg-shell` support (setting: `OWN_WINDOW`)
  - some code is in place but switching via `OWN_WINDOW` not implemented
- [ ] Window positioning
  - `xdg-shell`>v5.0 uses [offset](https://wayland.app/protocols/xdg-shell#xdg_positioner:request:set_offset); `wlr-layer-shell` uses [margins](https://wayland.app/protocols/wlr-layer-shell-unstable-v1#zwlr_layer_surface_v1:request:set_margin)
  - [ ] `wlr-layer-shell` window anchoring ([directly supported](https://wayland.app/protocols/wlr-layer-shell-unstable-v1#zwlr_layer_surface_v1:request:set_anchor))
  - [ ] `xdg-shell` window anchoring (compute)

# Inconsistency

This section lists inconsistencies that were introduced through supporting X11 first.

## Pointless feature gates

Features listed here should be 

- [ ] BUILD_ARGB
  - Disables color and transparency variables which are supported by default on Wayland.

## Compatibility

- [ ] BUILD_NVIDIA
  - Doesn't compile with only Wayland enabled