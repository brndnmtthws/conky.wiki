If you want to contribute to the development of conky you are very welcome and you can always look at one of the current issues or features requests [here](https://github.com/brndnmtthws/conky/issues). You are also welcomed to add new features you would like to see in conky.

Not much into programming but still want to help? You can always help expanding this wiki, improve the documentation (adding a small example or add build flag info to the options), make new scripts or make a tutorial. Anything to improve conky is much appreciated!

# Making a pull request
To submit code changes, please open pull requests against [the GitHub repository](https://github.com/brndnmtthws/conky/edit/master/README.md). Patches submitted in issues, email, or elsewhere will likely be ignored. Here's some general guidelines when submitting PRs:

 * In your pull request, please:
   * Describe the changes, why they were necessary, etc
   * Describe how the changes affect existing behaviour
   * Describe how you tested and validated your changes
   * Include any relevant screenshots/evidence demonstrating that the changes work and have been tested
 * Any new source files should include a GPLv3 license header
 * Any contributed code must be GPLv3 licensed

 * Make sure your code is clean and if you have added a new features some coder comments as documentation are appreciated.
 * Make sure your **commit messages are clear/informative and clean**.
 * If you have added **new variables or setting** make sure to update the syntax highlights:
   * [/extras/nano/](https://github.com/brndnmtthws/conky/blob/master/extras/nano/conky.nanorc)
   * [/extras/vim/](https://github.com/brndnmtthws/conky/tree/master/extras/vim/syntax)
 * If you have introduced or altered settings and/or variables make sure to **update the documentation**! A small example in the documentation is also encouraged. Do not forget to mention default values or required build flags if this applies to your change.
  * [/doc/](https://github.com/brndnmtthws/conky/tree/master/doc)
 * When you add a **build flag** make sure to update the ['static void print_version(void)'](https://github.com/brndnmtthws/conky/blob/master/src/conky.cc) function with your new flag.
 * When you add a new **console command** make sure to update the [`static void print_help(const char *prog_name)`](https://github.com/brndnmtthws/conky/blob/master/src/conky.cc) function with your new command.

# Reporting a bug
When you expiernce a bug you can make a new issue. If you report a bug please provide all related information about your system, conky installation and config file. Do **NOT forget to close the issue** if the problem was resolved! 

When you provide a config file please try to make a minimal example. The following config is a good starting point for testing a single variable. Use `conky -c /PATH/TO/CONFIG`. 

```
conky.config = {
    out_to_x = false,
    out_to_console = true,
};


conky.text = [[

]];
```

A great help to see what conky is doing, is to use the `-D` (debug) or `-DD` (extra debug) flags when you run conky. eg. `conky -DD -c /PATH/TO/CONFIG` 