## Compiling from source

### 1.9 and earlier versions

If you want to compile Conky yourself, make sure you have gcc, glibc,
gettext, autoconf, automake and the libraries for the features you
want and run:

```bash
$ ./autogen.sh
$ ./configure --help
# you'll now see a list with features
$ ./configure --enable-feature1 --disable-feature2 ...
$ make
```

After doing this, Conky will be available in the `src` subdirectory, if
you want it on a more 'sane' place, run the following as root:

```bash
$ make install
```

### 1.10 and later versions

Conky 2 will use cmake instead of autotools which means you won't need
autoconf and automake anymore but you'll need cmake.

You will need the tolua library ([Ref.](https://github.com/antonio-malcolm/conky-configs/wiki/How-To-Compile-Conky-And-Its-Lua-Bindings-From-Source)), which can be installed for Linux with `apt-get install libtolua-dev libtolua++5.1-dev`. You also need the following development packages if you keep the default cmake configuration: `apt-get install libimlib2-dev libncurses5-dev libx11-dev libxdamage-dev libxft-dev libxinerama-dev libxml2-dev`.  **For macOS you can get the required libraries using [these](https://npyl.github.io/emerald/conky-libraries-script) commands.**

Then, building Conky will work like this:

```bash
$ mkdir build
$ cd build
$ ccmake ..
# this will launch a curses-based UI where you can configure
# everything, when you are ready you can build as usual:
$ make  # This will compile Conky in the `src` subdirectory
$ make install
```

Instead of running `ccmake ..` you can also run `cmake ..` which will
just take the default values for everything.

#### BUILD_FLAGS

```bash
$ cmake -L | grep "^BUILD" | sed -e "s/:BOOL//" | column -t -s "="
BUILD_APCUPSD         ON
BUILD_ARGB            ON
BUILD_AUDACIOUS       OFF
BUILD_BMPX            OFF
BUILD_BUILTIN_CONFIG  ON
BUILD_CMUS            ON
BUILD_CURL            OFF
BUILD_EVE             ON
BUILD_HDDTEMP         ON
BUILD_HTTP            OFF
BUILD_I18N            ON
BUILD_IBM             ON
BUILD_ICAL            OFF
BUILD_ICONV           OFF
BUILD_IMLIB2          ON
BUILD_IOSTATS         ON
BUILD_IPV6            ON
BUILD_IRC             OFF
BUILD_JOURNAL         OFF
BUILD_LUA_CAIRO       OFF
BUILD_LUA_IMLIB2      OFF
BUILD_LUA_RSVG        OFF
BUILD_MATH            ON
BUILD_MOC             ON
BUILD_MPD             ON
BUILD_MYSQL           OFF
BUILD_NCURSES         ON
BUILD_NVIDIA          OFF
BUILD_OLD_CONFIG      ON
BUILD_PORT_MONITORS   ON
BUILD_PULSEAUDIO      OFF
BUILD_RSS             OFF
BUILD_WEATHER_METAR   ON
BUILD_WLAN            OFF
BUILD_X11             ON
BUILD_XDAMAGE         ON
BUILD_XDBE            ON
BUILD_XFT             ON
BUILD_XINERAMA        ON
BUILD_XMMS2           OFF
BUILD_XSHAPE          ON
```

Some variables will requires build flags to be enabled. You can download the
source code and compile with enabled flags. You can ask the maintainer to enable
them for future Conky versions.

## Conky on Operating Systems

### Arch Linux

```bash
$ pacman -S conky
```
```bash
# query aur database
$ yay -Ss conky
```
### Fedora

```bash
$ sudo yum install conky
```

### FreeBSD

```bash
# Conky is in ports in `sysutils/conky`.
$ cd /usr/ports/sysutils/conky
$ make install clean
```
```bash
# Alternatively, install the binary package.
$ pkg install conky
```

### Gentoo Linux

```bash
$ emerge conky
```

### Debian / Ubuntu

```bash
$ sudo apt-get install conky
```

### NixOS

```bash
$ nix-env -i conky
```
