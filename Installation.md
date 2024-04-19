## Compiling from source

### 1.9 and earlier versions

<details><summary>Outdated</summary><p>

If you want to compile Conky yourself, make sure you have gcc, glibc,
gettext, autoconf, automake and the libraries for the features you
want and run:

```bash
./autogen.sh
./configure --help
# you'll now see a list with features
./configure --enable-feature1 --disable-feature2 ...
make
```

After doing this, Conky will be available in the `src` subdirectory, if
you want it on a more 'sane' place, run `make install` as root.

</p></details>

### 1.10 and later versions

Conky makes use cmake instead of autotools which means you won't need
autoconf and automake anymore but you'll need cmake.

You'll need the following development packages if you keep the default cmake configuration: `apt-get install cmake libimlib2-dev libncurses5-dev libx11-dev libxdamage-dev libxft-dev libxinerama-dev libxml2-dev libxext-dev libcurl4-openssl-dev liblua5.3-dev`.  Note that your version of cmake must support C++17, which means it must be >=3.8.  Also note that the specific libcurl4-*-dev package that will be required will depend on what flavor of libcurl you have installed (openssl is the default).  **For macOS you can get the required libraries using [these](https://npyl.github.io/emerald/conky-libraries-script) commands.**

Then, building Conky will work like this:

```bash
mkdir build
cd build
ccmake ..
# this will launch a curses-based UI where you can configure
# everything, when you are ready you can build as usual:
cmake --build .  # This will compile Conky in the `src` subdirectory. You can run it with `./src/conky`.
cmake --install .
```

Instead of running `ccmake ..` (exactly like that, i.e. with two 'c's and two dots) you can also run `cmake ..` (with a single 'c') which will
just take the default values for everything.

#### BUILD_FLAGS

```bash
cmake -L | grep "^BUILD" | sed -e "s/:BOOL//" | column -t -s "="
Configuration for target conky
BUILD_APCUPSD          ON
BUILD_ARGB             ON
BUILD_AUDACIOUS        OFF
BUILD_BUILTIN_CONFIG   ON
BUILD_CMUS             ON
BUILD_CURL             OFF
BUILD_DOCS             OFF
BUILD_EXTRAS           OFF
BUILD_HTTP             OFF
BUILD_I18N             ON
BUILD_ICAL             OFF
BUILD_ICONV            OFF
BUILD_IMLIB2           ON
BUILD_INTEL_BACKLIGHT  OFF
BUILD_IOSTATS          ON
BUILD_IPGFREQ          OFF
BUILD_IRC              OFF
BUILD_JOURNAL          OFF
BUILD_LUA_CAIRO        OFF
BUILD_LUA_IMLIB2       OFF
BUILD_LUA_RSVG         OFF
BUILD_MATH             ON
BUILD_MOC              ON
BUILD_MOUSE_EVENTS     ON
BUILD_MPD              ON
BUILD_MYSQL            OFF
BUILD_NCURSES          ON
BUILD_NVIDIA           false
BUILD_OLD_CONFIG       ON
BUILD_PULSEAUDIO       OFF
BUILD_RSS              false
BUILD_WAYLAND          OFF
BUILD_WLAN             OFF
BUILD_X11              ON
BUILD_XDAMAGE          OFF
BUILD_XDBE             ON
BUILD_XFIXES           OFF
BUILD_XFT              ON
BUILD_XINERAMA         ON
BUILD_XINPUT           ON
BUILD_XMMS2            OFF
BUILD_XSHAPE           ON
```

Some variables will requires build flags to be enabled. You can download the
source code and compile with enabled flags. You can ask the maintainer to enable
them for future Conky versions.

## Conky on Operating Systems

### Arch Linux

```bash
pacman -S conky
```

```bash
# query aur database
yay -Ss conky
```
### Fedora

```bash
sudo dnf install conky
```

### FreeBSD

```bash
# Conky is in ports in `sysutils/conky`.
cd /usr/ports/sysutils/conky
make install clean
```
```bash
# Alternatively, install the binary package.
pkg install conky
```

### Gentoo Linux

```bash
emerge conky
```

### Debian / Ubuntu

```bash
sudo apt-get install conky
```

### NixOS

```bash
nix-env -i conky
```

### macOS

You'll need to first Install Xcode & Xcode command-line tools:

To install Xcode command-line tools run 
```bash
xcode-select --install
```

Additionally, you will need to install some libraries depending on the features you enable. This can be done using [Homebrew](https://brew.sh/) as follows:

```bash
brew install --force \
  cmake \
  freetype \
  gettext \
  imlib2 \
  lcov \
  librsvg \
  libxft \
  libxinerama \
  libxfixes \
  libxi \
  lua \
  pkg-config
```

You might need to install [XQuartz](https://www.xquartz.org/index.html) to get conky working.

```bash
mkdir build
cd build
cmake ..
cmake --build .
```

Refer to the [macOS GitHub Action](https://github.com/brndnmtthws/conky/blob/main/.github/workflows/build-and-test-macos.yaml) for an example.