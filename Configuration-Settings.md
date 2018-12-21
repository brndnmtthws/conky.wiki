Settings are used to configure the way Conky looks and behaves.

Depending on how your installation of Conky was compiled, not all of the
options listed below may be available. Use `conky -v` to see the enabled
options of your Conky installation. If you want to alter your options, you have
to recompile Conky. If you installed Conky as a package, you can contact the
maintainer and ask to add a build flag or compile Conky from source.

### Configuration Settings

See `man -P "less -p 'CONFIGURATION SETTINGS'" conky` for a complete list of
settings.

### Configuration File Syntax - 1.9 and earlier versions

 * The configuration settings should be located at the beginning of the config
   file.

 * Each line begins with the name of the setting, followed by a space and the
   arguments.

 * Settings without arguments uses the word `yes` or `no`.

 * The configuration settings should be followed by a `TEXT` line.

    ```
    update_interval 10
    out_to_console yes
    out_to_stderr no

    TEXT
    Example string.
    ```

### Configuration File Syntax - 1.10 and later versions

The config file uses [Lua](http://www.lua.org/) syntax.

 * The settings should start with `conky.config = {` and end with `};`.

 * Each setting begins with its name, followed by a `=`, and the arguments.

 * Each setting's arguments must be enclosed in single or double quotes
   unless the argument is a boolean or a number.

 * Settings without arguments can have `"yes"` or `"no"` as arguments.
   Alternatively, you can use `true` or `false`.

 * Settings should be separated by a comma. The last setting should not have a
   comma at the end, although the syntax is forgiving.

 * Templates now use the `[[ ]]` brackets.

    ```lua
    conky.config={
        update_interval=10,
        out_to_console=true,
        out_to_stderr="no",
        template0 = [[${top_mem name \1}${alignr}${top_mem mem \1}%]]
    };

    conky.text = [[
    Example string.
    ]]
    ```
