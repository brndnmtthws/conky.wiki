# Using Lua scripts in conky (Part 1)
---

# How does a lua script work

in conky there are several lua related settings and objects
primarily for using lua script there are 2 settings

    lua_load
    lua_draw_hook

that come before TEXT

lua_load is where you give conky the location of the script to use

eg. `lua_load /home/username/scripts/script.lua`

so that one is pretty easy to understand
the second line `lua_draw_hook` (can be `lua_draw_hook_pre` or `lua_draw_hook_post`)
tells conky which function to run from the lua script that was loaded.

This takes a little more explanation.

A bare bones lua script for use in conky might look like this.

    --this is a lua script for use in conky
    require 'cairo'

    function conky_main()
    if conky_window == nil then return end
    local cs = cairo_xlib_surface_create(conky_window.display, conky_window.drawable, conky_window.visual, conky_window.width, conky_window.height)
    cr = cairo_create(cs)
    local updates=tonumber(conky_parse('${updates}'))
    if updates>5 then
    --##############################
    print ("hello world")
    --##############################
    end-- if updates>5
    cairo_destroy(cr)
    cairo_surface_destroy(cs)
    cr=nil
    end-- end main function

line by line we have:

`--this is a lua script for use in conky`

anything preceded by `--` is a comment in lua

you can write a longer comment section starting with `--[[` and ending with `]]` like so

    --[[ this is a comment
    and it can span multiple
    lines until you end it with ]]
