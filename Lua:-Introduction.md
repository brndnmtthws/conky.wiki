# Lua in Conky

Since version 1.7.1, Conky has built-in [Lua](https://www.lua.org/) support.
Together with Cairo, RSVG and Imlib2 bindings, Lua allows you to draw custom
graphics, process data, implement your own graphs, and more.

To check whether your Conky installation supports Lua and its bindings, run:

```sh
conky -v
```

The relevant build flags are `BUILD_LUA_CAIRO`, `BUILD_LUA_RSVG`, and
`BUILD_LUA_IMLIB2`.

This part of the wiki was originally based on a cleaned up series of
[blog posts by mrpeachy on Crunchbang](https://web.archive.org/web/20220518035956/https://crunchbang.org/forums/viewtopic.php?id=17246).

While Lua syntax is backwards compatible with older Conky versions, the
configuration structure evolves over time as new functionality is added and
older code is improved on. Most scripts will, however, continue working across
versions — the only thing that might change are `require`s and some
Conky-specific functions (in case variables are deprecated and removed).

If you spot areas that could use clearer explanations or improved formatting,
feel free to contribute!

## Getting Started

1. [Lua Integration](./Lua:-Evaluation) — loading scripts, hooks, and basic
   setup
2. [Lua Basics](./Lua:-Lua-Basics) — language fundamentals for Conky scripting
3. [Drawing with Cairo](./Lua:-Drawing) — rendering text, shapes, and
   data-driven widgets
4. [Shell Integration](./Lua:-Shell-Integration) — running commands, timed
   execution, parsing output
5. [Image Rendering](./Lua:-Image-Rendering) — displaying raster images
   (Imlib2) and SVGs (RSVG)
6. [Mouse Events](./Lua:-Mouse-Events) — handling clicks, scrolls, and pointer
   movement

## Reference Documentation

- [Conky Variables](https://conky.cc/variables) — built-in variables usable
  from Lua via `conky_parse()`
- [Conky Configuration](https://conky.cc/config_settings) — all configuration
  options including `lua_*` hooks
- [Lua Reference Manual](https://www.lua.org/manual) — official Lua
  documentation
- [Cairo Manual](https://www.cairographics.org/manual/) — full Cairo API
  reference (Conky's bindings mirror this API)
- [Imlib2 API](https://docs.enlightenment.org/api/imlib2/html/) — Imlib2
  image library reference
- [RSVG Documentation](https://gnome.pages.gitlab.gnome.org/librsvg/) —
  librsvg SVG rendering reference

## Community Resources

- [Mr. Peachy's Lua blog](http://thepeachyblog.blogspot.be/2010_02_01_archive.html)
- [wlourf's Lua scripts](http://u-scripts.blogspot.be/2010/02/links-index.html)
- [TeoBigusGeekus Weather scripts](https://forums.bunsenlabs.org/viewtopic.php?id=189)
