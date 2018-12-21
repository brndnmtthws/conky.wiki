Variables are used to make Conky display information.

Depending on how your installation of Conky was compiled, not all of the
options listed below may be available. Use `conky -v` to see the enabled
options of your Conky installation. If you want to alter your options, you have
to recompile Conky. If you installed Conky as a package, you can contact the
maintainer and ask to add a build flag or compile Conky from source.

### Configuration Variables

See `man -P "less -p 'OBJECTS/VARIABLES'" conky` for a complete list of variables.

### Configuration File Syntax - 1.9 and earlier versions

 * The variables should be used inside the text section after the `TEXT` line.

 * Variables without arguments should be written like this: `$var` or `${var}`

 * Variables with arguments should be written like this: `${var arg1 arg2}`.

    ```
    TEXT
    I am on ${wireless_ap wlan0} and there
    are ${user_number} users on my system
    ```

### Configuration File Syntax - 1.10 and later versions

The config file uses [Lua](http://www.lua.org/) syntax.

 * The text section should start with `conky.text = [[` and end with `]]`.

 * The variables should be used inside the text section.

 * Variables without arguments should be written like this: `$var` or `${var}`.

 * Variables with arguments should be written like this: `${var arg1 arg2}`.


    ```lua
    conky.text = [[
    I am on ${wireless_ap wlan0} and there
    are ${user_number} users on my system
    ]]
    ```
