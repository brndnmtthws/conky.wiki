This page is very minimal and incomplete, if you feel like expanding this page please do!

# Convert to the new 1.10 syntax
Some things have changed since the release of 1.10, there is a new way of writing the settings and variables and some settings/variables are removed. The good news is the Lua API hasn't been changed so all your Lua scripts still work!

The easiest way to convert an existing config is to use the [convert.lua](https://github.com/brndnmtthws/conky/blob/master/extras/convert.lua) script. To use it simply type `./convert.lua your_config` in your terminal, be careful the config will be overwritten so **take a backup first**!

Unfortunately the convert script is not flawless, you might still need to tweak it somewhat but it should take take of the more annoying and tedious work (syntax change).

***

The most noticeable changes are the settings section, all the settings are now place in `conky.config = { settings here };` and the text is place in `conky.text = [[ text section ]];`.

The values in the config section are separated by a `,` and comments start with `-- this is a comment`. Colors do not use the `#` any more, so `#DCDCDC` becomes `DCDCDC`.

Also take a look here: [Settings](wiki/Configuration-Variables) and [Variables](wiki/Configuration-Variables). If you want an example of a new syntax config, take a look at the [default conky config](wiki/Default-Config).

