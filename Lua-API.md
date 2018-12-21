## APIs

APIs are functions you can call in your Lua scripts to interact with Conky.
See `man -P "less -p 'LUA API'" conky` for a complete list of
Conky Lua APIs.

## Information

Conky features built-in [Lua](http://www.lua.org/) support since
1.7.1.  Lua is a "lightweight, reflective, imperative and functional
programming language, designed as a scripting language with extensible
semantics as a primary goal" which makes it ideal
for integration into Conky. Together with the Cairo, RSVG and Imlib2 libraries (use build flags: `BUILD_LUA_CAIRO`, `BUILD_LUA_RSVG`, `BUILD_LUA_IMLIB2`) this allows for almost infinite possibilities. You can draw whatever you want, implement your own graphs, process data, ... To check if your conky installations supports these Lua libraries use `conky -v`. You can use any [variable](Configurations) from conky within Lua but you can also pass them to a Lua function when you call it in conky.

Here is an example on how to use a simple Lua script:
```lua
conky.config = {
    lua_load = '~/.conky/Test/cpu_graph.lua',
    lua_draw_hook_pre = 'main_graph',
};
```
This will load the Lua file `cpu_graph.lua` and call the Lua function `conky_main_graph` before it updates the text section of the config. For safety all the functions you want to be callable from within conky must start with `conky_` this prefix must not be added when calling your Lua function from your conky configuration (see the example). You can load multiple scripts separated by spaces.

You can load multiple scripts, just make sure the `conky_` functions within the Lua scripts have a unique name. Do you want to get started? See [Lua Tutorial](./Using-Lua-scripts-in-conky-(Part-01):-How-does-a-lua-script-work).
