Conky features built in [Lua](http://www.lua.org/) support since
1.7.1.  Lua is a "lightweight, reflective, imperative and functional
programming language, designed as a scripting language with extensible
semantics as a primary goal" which makes it ideal
for integration into Conky. Together with the Cairo, RSVG and Imlib2 libraries (use build flags: `BUILD_LUA_CAIRO`, `BUILD_LUA_RSVG`, `BUILD_LUA_IMLIB2`) this allows for almost infinite possibilities. You can draw whatever you want, implement your own graphs, process data, ... To check if your conky installations supports these Lua libraries use `conky -v`. You can use any [variable](/wiki/Configuration-Variables) from conky within Lua but you can also pass them to a Lua function when you call it in conky.

Here is an example on how to use a simple Lua script:


Do you want to ge started with Lua? [Here](/wiki/Using-Lua-scripts-in-conky:-How-does-a-lua-script-work) is a tutorial.

***

