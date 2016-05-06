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

After doing this conky will be available in the `src` subdirectory, if
you want it on a more 'sane' place, run the following as root:

```bash
$ make install
```

### 1.10 and later versions

Conky 2 will use cmake instead of autotools which means you won't need
autoconf and automake anymore but you'll need cmake.

You will need the tolua library ([Ref.](https://github.com/antonio-malcolm/conky-configs/wiki/How-To-Compile-Conky-And-Its-Lua-Bindings-From-Source)), which can be installed for Linux with `apt-get install libtolua-dev libtolua++5.1-dev`. You also need the following development packages if you keep the default cmake configuration: `apt-get install libx11-dev libxft-dev libxdamage-dev libncurses5-dev libxinerama-dev`.

Then, building conky will work like this:

```bash
$ mkdir build
$ cd build
$ ccmake ..
# this will launch a curses-based UI where you can configure
# everything, when you are ready you can build as usual:
$ make  # This will compile conky in the `src` subdirectory
$ make install
```

Instead of running `ccmake ..` you can also run `cmake ..` which will
just take the default values for everything.


## Conky on FreeBSD

Conky is in ports in `sysutils/conky`. To install it:

```bash
cd /usr/ports/sysutils/conky
make install clean
```


## Conky on Linux

### Arch

Conky is available in the Arch repositories, so you can install it the
normal way:

```bash
$ pacman -S conky
```

In addition, there are many variants of conky AUR.


###  Fedora

Conky is available in the Fedora repositories, so you can install it
the normal way:

```bash
$ sudo yum install conky
```


### RHEL/CentOS/Scientific

Conky is available in the EPEL repositories, install the relevant EPEL
config if you haven't already:

```bash
# chose one of the following
$ sudo yum localinstall --nogpgcheck http://download.fedoraproject.org/pub/epel/6/i386/epel-release-6-5.noarch.rpm
$ sudo yum localinstall --nogpgcheck http://download.fedoraproject.org/pub/epel/5/i386/epel-release-5-4.noarch.rpm

# install with
$ sudo yum install conky
```


### Gentoo

Conky is available in the Gentoo repositories, so you can install it
the normal way:

```bash
$ emerge conky
# or, if you use Paludis
$ cave resolve conky -x
```


### Debian and Ubuntu

Conky is available in both the Debian and Ubuntu repositories, so you
can install it the normal way:

```bash
$ sudo apt-get install conky
```


### Foresight

For Foresight Linux or any other rPath-based distro:

```bash
$ sudo conary update conky
```

### [NixOS](https://nixos.org)

Same as installing anything else on NixOS:

```bash
$ nix-env -i conky
```

At the time of writing (`Fri Apr 15 12:42:19 PDT 2016`) it looks like only `conky-1.10.1` is available. Once somebody updates it to version 2, if you don't see the update you can try to update your packages on Nix with `nix-channel --update`.