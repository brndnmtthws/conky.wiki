# Command Line Options

This is a list of all options on the command line that are available for the current release.

Example: `conky -p 5 -c /PATH/TO/CONFIG` will wait 5 seconds and launch the conky config of the specified path.

       -v, --version             version
       -q, --quiet               quiet mode
       -D, --debug               increase debugging output, ie. -DD for more debugging
       -c, --config=FILE         config file to load
       -C, --print-config        print the builtin default config to stdout
                                 e.g. 'conky -C > ~/.conkyrc' will create a new default config
       -d, --daemonize           daemonize, fork to background
       -h, --help                help
       -a, --alignment=ALIGNMENT text alignment on screen, {top,bottom,middle}_{left,right,middle}
       -f, --font=FONT           font to use
       -X, --display=DISPLAY     X11 display to use
       -o, --own-window          create own window to draw
       -b, --double-buffer       double buffer (prevents flickering)
       -w, --window-id=WIN_ID    window id to draw
       -x X                      x position
       -y Y                      y position
       -t, --text=TEXT           text to render, remember single quotes, like -t '$uptime'
       -u, --interval=SECS       update interval
       -i COUNT                  number of times to update Conky (and quit)
       -p, --pause=SECS          pause for SECS seconds at startup before doing anything

Last updated: 06/05/2016 (1.10.2)
