# Window Configuration Settings

Minimal conky configuration file can be completely empty. However, you'll likely
want to configure conky to be properly drawn on your system. Running `conky -C`
will output a [basic
configuration](https://github.com/brndnmtthws/conky/blob/main/data/conky.conf)
with settings you'll likely want to tweak to get the results you're happy with.

For exhaustive list of all settings, take a look at the [web
documentation](https://conky.cc/config_settings). This page serves as an
addendum - covering system specific options for popular WM/DE.

## Common issues

### Black flicker

This occurs when conky is drawing without double buffering. Compositors draw
conky as a partly black window until next frame/update is fully drawn.

This means you need to set `double_buffer = true`.

> [!NOTE]
>
> On Wayland this is the default behavior because all windows must double
> buffered by design. You don't need to specify this option - it will be
> ignored.

If the double buffer is not working you X11 installation is likely not loading
the double buffer extension. Open up the Xorg configuration file (usually
`/etc/X11/xorg.conf`) with your favourite text editor, and find the line that
says: `Section "Module"`. Then, after that line, add: `Load "dbe"`, restart Xorg
(my preferred method is the good-ole control+alt+backspace) and enjoy.

### Conky is not shown

This usually happens when there's another application drawing a window on top of
conky. This is a very common issue in X11 WMs that have desktop icons or an
application like feh for drawing the background.

This means you should set `own_window = true` and use any window type other than
`own_window = "override"` and `own_window = "desktop"`.

> [!NOTE]
>
> On Wayland `own_window` is always `true`, and `own_window` does nothing
> because all windows must either be `normal` or use a layer shell - allowing
> them to be drawn in the background. Conky uses
> [`bottom`](https://wayland.app/protocols/wlr-layer-shell-unstable-v1#zwlr_layer_shell_v1:enum:layer:entry:bottom)
> value here, so it should always be drawn above backgrounds.

# Window manager specific configuration

Some window managers (WMs) are very picky about window settings
(e.g. `own_window_[foo]`, see [Configurations](https://github.com/brndnmtthws/conky/wiki/Configurations))
that are required for Conky to render properly.

Using the wrong settings may cause issues like: wrong window
alignment, disappearing conky windows, flickering windows, bugged transparency,
no click-through, hidden desktop short-cuts, etc...

Since this may be confusing for new users or annoying when changing WMs
this page gives some WM specific tips and default window settings which
should work. Keep in mind the given settings may be altered by your preference
(eg. transparency level) and are just a starting point. Feel free to expand
this page with your favorite WM (or alternative settings) to help people
getting started with conky!

## Wayland

Conky works on any Wayland WMs that support [`wlr-layer-shell`](https://wayland.app/protocols/wlr-layer-shell-unstable-v1) extension. Wayland has no concept of "background" (root window), so if a WM doesn't support layers, conky can only open as a window (not yet implemented). If a WM has a custom layering extension, conky welcomes contributions for those.

That means that Conky can't run in the background in following window managers:
- Mutter (Gnome) - [WON'T FIX](https://gitlab.gnome.org/GNOME/mutter/-/issues/973) (see below for details)
- Weston

To make conky create a Wayland window, set the `out_to_x` property to `false`, and `out_to_wayland` to `true`:
```lua
-- ~/.config/conky/conky.conf
conky.config = {
    out_to_x = false,
    out_to_wayland = true,
};
```

### GNOME

The path GNOME devs seem to be taking is making it possible for compositors based on mutter to define their own protocols ([issue](https://gitlab.gnome.org/GNOME/mutter/-/issues/1053)), and then they will probably add their own protocol for window layers. When that happens, conky can be made to support that protocol (likely without feature gates), iff the protocol can support functionality needed by conky (drawing above desktop and behind other apps).

## X11

### GNOME (Ubuntu)

Requires `own_window_type = 'normal'` because GNOME has its own `desktop` window.

Use `own_window_hints` setting to make conky render below other windows:
```lua
own_window_hints = 'undecorated,sticky,below,skip_taskbar,skip_pager',
```

### XFCE (Cinnamon)

The following settings should work to enable transparency.

```lua
conky.config = {
    own_window = true,
    own_window_type = 'normal',
    own_window_transparent = false,
    own_window_hints = 'undecorated,sticky,below,skip_taskbar,skip_pager',
    own_window_argb_visual = true, own_window_argb_value = 192,

    double_buffer = true,
}
```

Window type of `normal` is required because XFCE uses a [`xfdesktop`](https://github.com/xfce-mirror/xfdesktop) [desktop](https://github.com/xfce-mirror/xfdesktop/blob/ce658d2dfca23c1a9816b82135b5017af4d9b763/src/xfce-desktop.c#L554) window to show the background, so using the same type might cause conky to get layered behind it.

By changing `own_window_argb_value`, you can alter the transparency. This does
not offer click through behaviour (icons behind conky windows can not be
selected/opened). To enable this feature your have to build conky with build
flag `BUILD_XSHAPE=ON`, to see if your conky installation is build with this
option check your `conky -v` output and search for `XSHAPE` under X11. If
unavailable you have to recompile conky with said build flag enabled.

Alternatively, you can specify `own_window_transparent` to `true` to make the window entirely transparent instead.

Possible issues:

 * Black flickering may occur on transparent conky windows. This is caused by a
   design decision in Gnome (on which cinnamon is build) which has a black root
   window instead of the set background image [source needed]. Currently there
   is no work around (gnome "issue").
 * If you have got an alignment issue, everything draws on the left, make sure
   the option 'Disable workarounds' is disabled, see
   [issue](https://github.com/linuxmint/Cinnamon/issues/5566). To disable this
   option use: `gsettings set org.cinnamon.desktop.wm.preferences
   disable-workarounds false`, thanks to
   [SethDusek](https://github.com/brndnmtthws/conky/issues/228) for solving
   this issue.

### MATE

Due to `caja` being used for desktop rendering (see related [issue](https://github.com/brndnmtthws/conky/issues/1107)), MATE requires `own_window_type = 'normal'` same as [GNOME](#gnome-ubuntu).

### LXDE & LXQt

Both LXDE & LXQt DEs use desktop panels ([LXPanel](https://github.com/lxde/lxpanel) & [lxqt-panel](https://github.com/lxqt/lxqt-panel), respectively). Same rules as in [GNOME](#gnome-ubuntu) apply - `desktop` window type hides conky when desktop is clicked and as such, `desktop` window type is not a good fit for these DEs. Use `'normal'` instead.

### Awesome 4.0

Awesome-wm doesn't draw other windows over Conky, which then takes a lot of
screen estate. Conky simply does not appear with `own_window = false`. Try this to
enable background.

```lua
conky.config = {
    own_window = true,
    own_window_type = 'override',
}
```

# GNU screen

Conky can be configured to display stats in a screen or tmux session.

![Gnu Screen](images/Conkyandgnuscreen.jpg)

```lua
-- ~/.conkyrc
conky.config = {
    out_to_x = false,
    out_to_console = true,
    total_run_times = 1 -- must be 1, screen will do the refreshing, not Conky.
};
-- EVERYTHING MUST BE ON A SINGLE LINE!
conky.text = [[${time %H:%M}|free space:${fs_free /}|$loadavg|free mem:$memeasyfree]]
```

```bash
# ~/.screenrc
hardstatus on
backtick 1 5 5 conky -c /home/user/.conkyrc
hardstatus alwayslastline "%=%1`"
```
