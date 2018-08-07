Variables are used to make conky display information.  They can only be used in the text section of your configuration.

Depending on how your installation of conky was compiled, not all of the options listed below may be available. Use `conky -v` to see the enabled options of your conky installation. If you want to alter your options, you have to recompile conky. If you installed conky as a package, you can contact the maintainer of said package and ask to add a build flag or compile conky from source.

# Configuration File Syntax

## 1.9 and earlier versions

 * The variables should be used inside the text section--that is, everything after the `TEXT` line that ends the [[configuration settings|Configuration Settings]].
 
 * Variables _without_ arguments should be written like this: `$variable`

 * Variables _with_ arguments should be written
   like this: `${variable argument1 argument2}`

Example:

    TEXT
    I am on ${wireless_ap wlan0} and there
    are $user_number users on my system

## 1.10 and later versions

These versions use [Lua](http://www.lua.org/) syntax.

 * The variables should be used inside the text section. Start the text
   section with `conky.text = [[ and end it with ]]`.
 
 * Variables _without_ arguments should be written like this: `$variable`

 * Variables _with_ arguments should be written
   like this: `${variable argument1 argument2}`

Example:

    conky.text = [[
    I am on ${wireless_ap wlan0} and there
    are $user_number users on my system
    ]]

***

# Configuration Variables

Note: To see the complete list of variables that are available in your version of conky, see the man page (`man conky`). Alternatively, you can use the [.html documentation pages](http://conky.sourceforge.net/documentation.html).


<table cellpadding="3" style="max-width: 100%; overflow: visible;">
<tr bgcolor="#eecfa1">
<th>Variable</th>
<th>Arguments () = optional</th>
<th>Explanation</th>
</tr>
<tr bgcolor="#fffafa">
<td align="center">acpiacadapter</td>
<td align="center">(adapter)</td>
<td>ACPI ac adapter state. On linux, the adapter option specifies the
        subfolder of /sys/class/power_supply containing the state information (tries "AC"
        and "ADP1" if there is no argument given). Non-linux systems ignore it.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">acpifan</td>
<td align="center"></td>
<td>ACPI fan state 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">acpitemp</td>
<td align="center"></td>
<td>ACPI temperature in C. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">addr</td>
<td align="center">(interface)</td>
<td>IP address for an interface, or "No Address" if
        no address is assigned. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">addrs</td>
<td align="center">(interface)</td>
<td>IP addresses for an interface (if one - works
        like addr). Linux only. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">adt746xcpu</td>
<td align="center"></td>
<td>CPU temperature from therm_adt746x 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">adt746xfan</td>
<td align="center"></td>
<td>Fan speed from therm_adt746x 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">alignc</td>
<td align="center">(num)</td>
<td>Align text to centre 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">alignr</td>
<td align="center">(num)</td>
<td>Right-justify text, with space of N 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">apcupsd</td>
<td align="center">host</td>
<td>Sets up the connection to apcupsd daemon. Prints
        nothing, defaults to localhost:3551 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">apcupsd_cable</td>
<td align="center"></td>
<td>Prints the UPS connection type. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">apcupsd_charge</td>
<td align="center"></td>
<td>Current battery capacity in percent. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">apcupsd_lastxfer</td>
<td align="center"></td>
<td>Reason for last transfer from line to battery. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">apcupsd_linev</td>
<td align="center"></td>
<td>Nominal input voltage. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">apcupsd_load</td>
<td align="center"></td>
<td>Current load in percent. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">apcupsd_loadbar</td>
<td align="center"></td>
<td>Bar showing current load. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">apcupsd_loadgauge</td>
<td align="center">(height),(width)</td>
<td>Gauge that shows current load. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">apcupsd_loadgraph</td>
<td align="center">(height),(width) (gradient colour 1) (gradient
            colour 2) (scale) (-t) (-l)</td>
<td>History graph of current load. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">apcupsd_model</td>
<td align="center"></td>
<td>Prints the model of the UPS. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">apcupsd_name</td>
<td align="center"></td>
<td>Prints the UPS user-defined name. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">apcupsd_status</td>
<td align="center"></td>
<td>Prints current status (on-line, on-battery). 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">apcupsd_temp</td>
<td align="center"></td>
<td>Current internal temperature. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">apcupsd_timeleft</td>
<td align="center"></td>
<td>Time left to run on battery. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">apcupsd_upsmode</td>
<td align="center"></td>
<td>Prints the UPS mode (e.g. standalone). 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">apm_adapter</td>
<td align="center"></td>
<td>Display APM AC adapter status (FreeBSD, OpenBSD only) 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">apm_battery_life</td>
<td align="center"></td>
<td>Display APM battery life in percent (FreeBSD, OpenBSD
        only) 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">apm_battery_time</td>
<td align="center"></td>
<td>Display remaining APM battery life in hh:mm:ss or
        "unknown" if AC adapterstatus is on-line or charging
        (FreeBSD, OpenBSD only) 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">audacious_bar</td>
<td align="center">(height),(width)</td>
<td>Progress bar 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">audacious_bitrate</td>
<td align="center"></td>
<td>Bitrate of current tune 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">audacious_channels</td>
<td align="center"></td>
<td>Number of audio channels of current tune 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">audacious_filename</td>
<td align="center"></td>
<td>Full path and filename of current tune 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">audacious_frequency</td>
<td align="center"></td>
<td>Sampling frequency of current tune 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">audacious_length</td>
<td align="center"></td>
<td>Total length of current tune as MM:SS 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">audacious_length_seconds</td>
<td align="center"></td>
<td>Total length of current tune in seconds 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">audacious_main_volume</td>
<td align="center"></td>
<td>The current volume fetched from Audacious 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">audacious_playlist_length</td>
<td align="center"></td>
<td>Number of tunes in playlist 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">audacious_playlist_position</td>
<td align="center"></td>
<td>Playlist position of current tune 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">audacious_position</td>
<td align="center"></td>
<td>Position of current tune (MM:SS) 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">audacious_position_seconds</td>
<td align="center"></td>
<td>Position of current tune in seconds 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">audacious_status</td>
<td align="center"></td>
<td>Player status (Playing/Paused/Stopped/Not
        running) 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">audacious_title</td>
<td align="center">(max length)</td>
<td>Title of current tune with optional maximum
        length specifier 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">battery</td>
<td align="center">(num)</td>
<td>Battery status and remaining percentage capacity
        of ACPI or APM battery. ACPI battery number can be given as
        argument (default is BAT0). 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">battery_bar</td>
<td align="center">(height),(width) (num)</td>
<td>Battery percentage remaining of ACPI battery in a
        bar. ACPI battery number can be given as argument (default
        is BAT0, use all to get the mean percentage remaining for
        all batteries).
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">battery_percent</td>
<td align="center">(num)</td>
<td>Battery percentage remaining for ACPI battery.
        ACPI battery number can be given as argument (default is
        BAT0, use all to get the mean percentage remaining for
        all batteries).
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">battery_short</td>
<td align="center">(num)</td>
<td>Battery status and remaining percentage capacity
        of ACPI or APM battery. ACPI battery number can be given as
        argument (default is BAT0). This mode display a short
        status, which means that C is displayed instead of
        charging, D for discharging, F for full, N for not present,
        E for empty and U for unknown. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">battery_time</td>
<td align="center">(num)</td>
<td>Battery charge/discharge time remaining of ACPI
        battery. ACPI battery number can be given as argument
        (default is BAT0). 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">blink</td>
<td align="center">text_and_other_conky_vars</td>
<td>Let 'text_and_other_conky_vars' blink on and off.
        
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">bmpx_album</td>
<td align="center"></td>
<td>Album in current BMPx track 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">bmpx_artist</td>
<td align="center"></td>
<td>Artist in current BMPx track 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">bmpx_bitrate</td>
<td align="center"></td>
<td>Bitrate of the current BMPx track 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">bmpx_title</td>
<td align="center"></td>
<td>Title of the current BMPx track 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">bmpx_track</td>
<td align="center"></td>
<td>Track number of the current BMPx track 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">bmpx_uri</td>
<td align="center"></td>
<td>URI of the current BMPx track 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">buffers</td>
<td align="center"></td>
<td>Amount of memory buffered 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">cached</td>
<td align="center"></td>
<td>Amount of memory cached 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">cmdline_to_pid</td>
<td align="center">string</td>
<td>PID of the first process that has string in it's
	commandline
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">cmus_aaa</td>
<td align="center"></td>
<td>Print aaa status of cmus (all/artist/album).
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">cmus_album</td>
<td align="center"></td>
<td>Prints the album of the current cmus song.
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">cmus_artist</td>
<td align="center"></td>
<td>Prints the artist of the current cmus song.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">cmus_curtime</td>
<td align="center"></td>
<td>Current time of the current cmus song.
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">cmus_file</td>
<td align="center"></td>
<td>Print the file name of the current cmus song
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">cmus_date</td>
<td align="center"></td>
<td>Print the date of the current cmus song
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">cmus_genre</td>
<td align="center"></td>
<td>Print the genre name of the current cmus song
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">cmus_percent</td>
<td align="center"></td>
<td>Percent of song's progress.
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">cmus_progress</td>
<td align="center">(height),(width)</td>
<td>cmus' progress bar.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">cmus_random</td>
<td align="center"></td>
<td>Random status of cmus (on/off).
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">cmus_repeat</td>
<td align="center"></td>
<td>Repeat status of cmus (song/all/off).
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">cmus_state</td>
<td align="center"></td>
<td>Current state of cmus (playing, paused, stopped etc).
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">cmus_timeleft</td>
<td align="center"></td>
<td>Time left of the current cmus song.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">cmus_title</td>
<td align="center"></td>
<td>Prints the title of the current cmus song.
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">cmus_totaltime</td>
<td align="center"></td>
<td>Total length of the current cmus song.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">cmus_track</td>
<td align="center"></td>
<td>Print track number of current cmus song.
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">color</td>
<td align="center">(color)</td>
<td>Change drawing color to 'color' which is a name of
        a color or a hexcode preceded with # (for example #0A1B2C ).
        If you use ncurses only the following colors are supported:
	red,green,yellow,blue,magenta,cyan,black,white.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">colorN</td>
<td align="center"></td>
<td>Change drawing color to colorN configuration
        option, where N is a digit between 0 and 9, inclusively. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">combine</td>
<td align="center">var1 var2</td>
<td>Places the lines of var2 to the right of the
        lines of var1 separated by the chars that are put between
        var1 and var2. For example: ${combine ${head /proc/cpuinfo
        2} - ${head /proc/meminfo 1}} gives as output
        "cpuinfo_line1 - meminfo_line1" on line 1 and
        "cpuinfo_line2 -" on line 2. $combine vars can also be
        nested to place more vars next to each other. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">conky_build_arch</td>
<td align="center"></td>
<td>CPU architecture Conky was built for 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">conky_build_date</td>
<td align="center"></td>
<td>Date Conky was built 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">conky_version</td>
<td align="center"></td>
<td>Conky version 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">cpu</td>
<td align="center">(cpuN)</td>
<td>CPU usage in percents. For SMP machines, the CPU
        number can be provided as an argument. ${cpu cpu0} is the
        total usage, and ${cpu cpuX} (X &gt;= 1) are individual
        CPUs. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">cpubar</td>
<td align="center">(cpuN) (height),(width)</td>
<td>Bar that shows CPU usage, height is bar's height
        in pixels. See $cpu for more info on SMP. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">cpugauge</td>
<td align="center">(cpuN) (height),(width)</td>
<td>Elliptical gauge that shows CPU usage, height and
        width are gauge's vertical and horizontal axis
        respectively. See $cpu for more info on SMP. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">cpugraph</td>
<td align="center">(cpuN) (height),(width) (gradient colour 1)
            (gradient colour 2) (scale) (-t) (-l)</td>
<td>CPU usage graph, with optional colours in hex,
        minus the #. See $cpu for more info on SMP. Uses a
        logarithmic scale (to see small numbers) when you use the
        -l switch. Takes the switch '-t' to use a temperature
        gradient, which makes the gradient values change depending
        on the amplitude of a particular graph value (try it and
        see). 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">curl</td>
<td align="center">url (interval_in_minutes)</td>
<td>
            Download data from URI using Curl at the
            specified interval. The interval may be a positive floating
            point value (0 is allowed), otherwise defaults to 15
            minutes. Most useful when used in conjunction with Lua
            and the Lua API. This object is threaded, and once a
            thread is created it can't be explicitly destroyed.
            One thread will run for each URI specified. You can use
            any protocol that Curl supports.
	<p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">desktop</td>
<td align="center"></td>
<td>Number of the desktop on which conky is running
        or the message "Not running in X" if this is the case. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">desktop_name</td>
<td align="center"></td>
<td>Name of the desktop on which conky is running or
        the message "Not running in X" if this is the case. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">desktop_number</td>
<td align="center"></td>
<td>Number of desktops or the message "Not running in
        X" if this is the case. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">disk_protect</td>
<td align="center">device</td>
<td>Disk protection status, if supported (needs
        kernel-patch). Prints either "frozen" or "free " (note the
        padding). 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">diskio</td>
<td align="center">(device)</td>
<td>Displays current disk IO. Device is optional, and
       takes the form of sda for /dev/sda. A block device label can
       be specified with label:foo. Individual partitions are also
       allowed.
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">diskio_read</td>
<td align="center">(device)</td>
<td>Displays current disk IO for reads. Device as in
        diskio. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">diskio_write</td>
<td align="center">(device)</td>
<td>Displays current disk IO for writes. Device as in
        diskio. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">diskiograph</td>
<td align="center">(device) (height),(width) (gradient colour 1)
            (gradient colour 2) (scale) (-t) (-l)</td>
<td>Disk IO graph, colours defined in hex, minus the
        #. If scale is non-zero, it becomes the scale for the
        graph. Uses a logarithmic scale (to see small numbers) when
        you use -l switch. Takes the switch '-t' to use a
        temperature gradient, which makes the gradient values
        change depending on the amplitude of a particular graph
        value (try it and see). 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">diskiograph_read</td>
<td align="center">(device) (height),(width) (gradient colour 1)
            (gradient colour 2) (scale) (-t) (-l)</td>
<td>Disk IO graph for reads, colours defined in hex,
        minus the #. If scale is non-zero, it becomes the scale for
        the graph. Device as in diskio. Uses a logarithmic scale
        (to see small numbers) when you use -l switch. Takes the
        switch '-t' to use a temperature gradient, which makes the
        gradient values change depending on the amplitude of a
        particular graph value (try it and see). 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">diskiograph_write</td>
<td align="center">(device) (height),(width) (gradient colour 1)
            (gradient colour 2) (scale) (-t) (-l)</td>
<td>Disk IO graph for writes, colours defined in hex,
        minus the #. If scale is non-zero, it becomes the scale for
        the graph. Device as in diskio. Uses a logarithmic scale
        (to see small numbers) when you use -l switch. Takes the
        switch '-t' to use a temperature gradient, which makes the
        gradient values change depending on the amplitude of a
        particular graph value (try it and see). 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">distribution</td>
<td align="center"></td>
<td>The name of the distribution. It could be that some
        of the untested distributions will show up wrong or as "unknown",
        if that's the case post a bug on sourceforge, make sure it
        contains the name of your distribution, the contents of
        /proc/version and if there is a file that only exists on your
        distribution, also add the path of that file in the bug. If there
        is no such file, please add another way which we can use to identify
        your distribution.
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">downspeed</td>
<td align="center">(net)</td>
<td>Download speed in suitable IEC units 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">downspeedf</td>
<td align="center">(net)</td>
<td>Download speed in KiB with one decimal 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">downspeedgraph</td>
<td align="center">(netdev) (height),(width) (gradient colour 1)
            (gradient colour 2) (scale) (-t) (-l)</td>
<td>Download speed graph, colours defined in hex,
        minus the #. If scale is non-zero, it becomes the scale for
        the graph. Uses a logarithmic scale (to see small numbers)
        when you use -l switch. Takes the switch '-t' to use a
        temperature gradient, which makes the gradient values
        change depending on the amplitude of a particular graph
        value (try it and see). 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">draft_mails</td>
<td align="center">(maildir)</td>
<td>Number of mails marked as draft in the specified
        mailbox or mail spool if not. Only maildir type mailboxes
        are supported, mbox type will return -1. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">else</td>
<td align="center"></td>
<td>Text to show if any of the above are not true 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">endif</td>
<td align="center"></td>
<td>Ends an $if block. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">entropy_avail</td>
<td align="center"></td>
<td>Current entropy available for crypto freaks 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">entropy_bar</td>
<td align="center">(height),(width)</td>
<td>Normalized bar of available entropy for crypto
        freaks 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">entropy_perc</td>
<td align="center"></td>
<td>Percentage of entropy available in comparison to
        the poolsize 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">entropy_poolsize</td>
<td align="center"></td>
<td>Total size of system entropy pool for crypto
        freaks 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">eval</td>
<td align="center">string</td>
<td>Evaluates given string according to the rules of
        conky.text interpretation, i.e. parsing any contained text object
        specifications into their output, any occuring '$$' into a
        single '$' and so on. The output is then being parsed
        again. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">eve</td>
<td align="center">api_userid api_key character_id</td>
<td>Fetches your currently training skill from the
        Eve Online API servers (http://www.eve-online.com/) and
        displays the skill along with the remaining training time. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">exec</td>
<td align="center">command</td>
<td>Executes a shell command and displays the output
        in conky. Warning: this takes a lot more resources than
        other variables. I'd recommend coding wanted behaviour in C/C++
        and posting a patch.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">execbar</td>
<td align="center">(height),(width)</td>
<td>Same as exec, except if the first value returned is
        a value between 0-100, it will use that number to draw a
        horizontal bar. The height and width parameters are optional,
        and default to the default_bar_height and default_bar_width
        config settings, respectively.
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">execgauge</td>
<td align="center">(height),(width)</td>
<td>Same as exec, except if the first value returned is
        a value between 0-100, it will use that number to draw a
        round gauge (much like a vehicle speedometer). The height and
        width parameters are optional, and default to the
        default_gauge_height and default_gauge_width config settings,
        respectively.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">execgraph</td>
<td align="center">command</td>
<td>
        <p>Draws a horizontally scrolling graph with values
        from 0-100 plotted on the vertical axis. All parameters
        following the command are optional. Gradient colors can
        be specified as hexadecimal values with no 0x or #
        prefix. Use the -t switch to enable a temperature
        gradient, so that small values are "cold" with color 1
        and large values are "hot" with color 2. Without the -t
        switch, the colors produce a horizontal gradient
        spanning the width of the graph. The scale parameter
        defines the maximum value of the graph. Use the -l
        switch to enable a logarithmic scale, which helps to see
        small values. The default size for graphs can be
        controlled via the default_graph_height and
        default_graph_width config settings.</p>
        <p>If you need to execute a command with spaces, you
        have a couple options: 1) wrap your command in
        double-quotes, or 2) put your command into a separate
        file, such as ~/bin/myscript.sh, and use that as your
        execgraph command. Remember to make your script
        executable!</p>
        <p>In the following example, we set up execgraph to
        display seconds (0-59) on a graph that is 50px high and 200px
        wide, using a temperature gradient with colors ranging from red
        for small values (FF0000) to yellow for large values (FFFF00).
        We set the scale to 60.</p>
        <p>${execgraph ~/seconds.sh 50,200 FF0000
        FFFF00 60 -t}</p>
        </td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">execi</td>
<td align="center">interval</td>
<td>Same as exec, but with a specific interval in
        seconds. The interval can't be less than the update_interval
        in your configuration. See also $texeci.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">execibar</td>
<td align="center">interval</td>
<td>Same as execbar, but with an interval.
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">execigauge</td>
<td align="center">interval</td>
<td>Same as execgauge, but with an interval.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">execigraph</td>
<td align="center">interval</td>
<td>Same as execgraph, but with an interval.
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">execp</td>
<td align="center">command</td>
<td>Executes a shell command and displays the output
        in conky. Warning: this takes a lot more resources than
        other variables. I'd recommend coding wanted behaviour in C/C++
        and posting a patch. This differs from $exec in that it
        parses the output of the command, so you can insert things
        like ${color red}hi!${color} in your script and have it
        correctly parsed by Conky. Caveats: Conky parses and
        evaluates the output of $execp every time Conky loops, and
        then destroys all the objects. If you try to use anything
        like $execi within an $execp statement, it will
        functionally run at the same interval that the $execp
        statement runs, as it is created and destroyed at every
        interval.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">execpi</td>
<td align="center">interval</td>
<td>Same as execp, but with an interval. Note that
        the output from the $execpi command is still parsed
        and evaluated at every interval.
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">flagged_mails</td>
<td align="center">(maildir)</td>
<td>Number of mails marked as flagged in the
        specified mailbox or mail spool if not. Only maildir type
        mailboxes are supported, mbox type will return -1. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">font</td>
<td align="center">(font)</td>
<td>Specify a different font. This new font will
        apply to the current line and everything following. You can
        use a $font with no arguments to change back to the default
        font (much like with $color) 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">format_time</td>
<td align="center">seconds format</td>
<td>Format time given in seconds. This var only works when
	the times_in_seconds configuration setting is on. Format is a string
	that should start and end with a "-char. The "-chars are not
	part of the output, \w,\d,\h,\m,\s,\(,\) and \\ are replaced by
	weeks,days,hours,minutes,seconds,(,) and \. If you leave out a unit,
	it's value will be expressed in the highest unite lower then the
	one left out. Text between ()-chars will not be visible if a
	replaced unit in this text is 0. If seconds is a decimal number
	then you can see the numbers behind the point by using \S
	followed by a number that specifies the amount of
	digits behind the point that you want to see (maximum 9).
	You can also place a 'x' behind \S so you have all digits behind
	the point and no trailing zero's. (also maximum 9)
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">forwarded_mails</td>
<td align="center">(maildir)</td>
<td>Number of mails marked as forwarded in the
        specified mailbox or mail spool if not. Only maildir type
        mailboxes are supported, mbox type will return -1. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">freq</td>
<td align="center">(n)</td>
<td>Returns CPU #n's frequency in MHz. CPUs are
        counted from 1. If omitted, the parameter defaults to 1. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">freq_g</td>
<td align="center">(n)</td>
<td>Returns CPU #n's frequency in GHz. CPUs are
        counted from 1. If omitted, the parameter defaults to 1. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">fs_bar</td>
<td align="center">(height),(width) fs</td>
<td>Bar that shows how much space is used on a file
        system. height is the height in pixels. fs is any file on
        that file system. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">fs_bar_free</td>
<td align="center">(height),(width) fs</td>
<td>Bar that shows how much space is free on a file
        system. height is the height in pixels. fs is any file on
        that file system. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">fs_free</td>
<td align="center">(fs)</td>
<td>Free space on a file system available for users. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">fs_free_perc</td>
<td align="center">(fs)</td>
<td>Free percentage of space on a file system
        available for users. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">fs_size</td>
<td align="center">(fs)</td>
<td>File system size. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">fs_type</td>
<td align="center">(fs)</td>
<td>File system type. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">fs_used</td>
<td align="center">(fs)</td>
<td>File system used space. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">fs_used_perc</td>
<td align="center">(fs)</td>
<td>Percent of file system used space. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">goto</td>
<td align="center">x</td>
<td>The next element will be printed at position 'x'.
        
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">gw_iface</td>
<td align="center"></td>
<td>Displays the default route's interface or
        "multiple"/"none" accordingly. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">gw_ip</td>
<td align="center"></td>
<td>Displays the default gateway's IP or
        "multiple"/"none" accordingly. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">hddtemp</td>
<td align="center">(dev)</td>
<td>Displays temperature of a selected hard disk
		drive as reported by the hddtemp daemon. Use hddtemp_host
		and hddtemp_port to specify a host and port for all hddtemp
		objects. If no dev parameter is given, the first disk returned
		by the hddtemp daemon is used.
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">head</td>
<td align="center">logfile lines (next_check)</td>
<td>Displays first N lines of supplied text file. The
        file is checked every 'next_check' update. If next_check is
        not supplied, Conky defaults to 2. Max of 30 lines can be
        displayed, or until the text buffer is filled. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">hr</td>
<td align="center">(height)</td>
<td>Horizontal line, height is the height in pixels 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">hwmon</td>
<td align="center">(dev) type n (factor offset)</td>
<td>Hwmon sensor from sysfs (Linux 2.6). Parameter
        dev may be omitted if you have only one hwmon device.
        Parameter type is either 'in' or 'vol' meaning voltage;
        'fan' meaning fan; 'temp' meaning temperature; 'temp2'
        meaning floating temperature. Parameter n
        is number of the sensor. See /sys/class/hwmon/ on your
        local computer. The optional arguments 'factor' and
        'offset' allow precalculation of the raw input, which is
        being modified as follows: 'input = input * factor +
        offset'. Note that they have to be given as decimal values
        (i.e. contain at least one decimal place). 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">i2c</td>
<td align="center">(dev) type n (factor offset)</td>
<td>I2C sensor from sysfs (Linux 2.6). Parameter dev
        may be omitted if you have only one I2C device. Parameter
        type is either 'in' or 'vol' meaning voltage; 'fan' meaning
        fan; 'temp' meaning temperature. Parameter n is number of
        the sensor. See /sys/bus/i2c/devices/ on your local
        computer. The optional arguments 'factor' and 'offset'
        allow precalculation of the raw input, which is being
        modified as follows: 'input = input * factor + offset'.
        Note that they have to be given as decimal values (i.e.
        contain at least one decimal place). 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">i8k_ac_status</td>
<td align="center"></td>
<td>If running the i8k kernel driver for Inspiron
        laptops, displays whether ac power is on, as listed in
        /proc/i8k (translated to human-readable). Beware that this
        is by default not enabled by i8k itself. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">i8k_bios</td>
<td align="center"></td>
<td>If running the i8k kernel driver for Inspiron
        laptops, displays the bios version as listed in /proc/i8k. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">i8k_buttons_status</td>
<td align="center"></td>
<td>If running the i8k kernel driver for Inspiron
        laptops, displays the volume buttons status as listed in
        /proc/i8k. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">i8k_cpu_temp</td>
<td align="center"></td>
<td>If running the i8k kernel driver for Inspiron
        laptops, displays the cpu temperature in Celsius, as
        reported by /proc/i8k. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">i8k_left_fan_rpm</td>
<td align="center"></td>
<td>If running the i8k kernel driver for Inspiron
        laptops, displays the left fan's rate of rotation, in
        revolutions per minute as listed in /proc/i8k. Beware, some
        laptops i8k reports these fans in reverse order. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">i8k_left_fan_status</td>
<td align="center"></td>
<td>If running the i8k kernel driver for Inspiron
        laptops, displays the left fan status as listed in
        /proc/i8k (translated to human-readable). Beware, some
        laptops i8k reports these fans in reverse order. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">i8k_right_fan_rpm</td>
<td align="center"></td>
<td>If running the i8k kernel driver for Inspiron
        laptops, displays the right fan's rate of rotation, in
        revolutions per minute as listed in /proc/i8k. Beware, some
        laptops i8k reports these fans in reverse order. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">i8k_right_fan_status</td>
<td align="center"></td>
<td>If running the i8k kernel driver for Inspiron
        laptops, displays the right fan status as listed in
        /proc/i8k (translated to human-readable). Beware, some
        laptops i8k reports these fans in reverse order. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">i8k_serial</td>
<td align="center"></td>
<td>If running the i8k kernel driver for Inspiron
        laptops, displays your laptop serial number as listed in
        /proc/i8k. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">i8k_version</td>
<td align="center"></td>
<td>If running the i8k kernel driver for Inspiron
        laptops, displays the version formatting of /proc/i8k. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">ibm_brightness</td>
<td align="center"></td>
<td>If running the IBM ACPI, displays the brigtness
        of the laptops's LCD (0-7). 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">ibm_fan</td>
<td align="center"></td>
<td>If running the IBM ACPI, displays the fan speed. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">ibm_temps</td>
<td align="center">N</td>
<td>If running the IBM ACPI, displays the
        temperatures from the IBM temperature sensors (N=0..7)
        Sensor 0 is on the CPU, 3 is on the GPU. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">ibm_thinklight</td>
<td align="center"></td>
<td>If running the IBM ACPI, displays the status of your
            ThinkLight™. Value is either 'on', 'off' or 'unknown'.
            <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">ibm_volume</td>
<td align="center"></td>
<td>If running the IBM ACPI, displays the "master"
        volume, controlled by the volume keys (0-14). 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">ical</td>
<td align="center">number file</td>
<td>Shows title of event number 'number' in the ical (RFC 5545) file
        'file'. The events are first ordered by starting time, events that started
        in the past are  ignored. The events that are shown are the VEVENTS, the
        title that is shown is the SUMMARY and the starting time used for sorting
        is DTSTART .
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">irc</td>
<td align="center">server(:port) #channel</td>
<td>Shows everything that's being told in #channel on IRCserver
        'server'. TCP-port 6667 is used for the connection unless 'port' is
        specified.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">iconv_start</td>
<td align="center">codeset_from codeset_to</td>
<td>Convert text from one codeset to another using
        GNU iconv. Needs to be stopped with iconv_stop. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">iconv_stop</td>
<td align="center"></td>
<td>Stop iconv codeset conversion. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">if_empty</td>
<td align="center">(var)</td>
<td>if conky variable VAR is empty, display
        everything between $if_empty and the matching $endif 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">if_existing</td>
<td align="center">file (string)</td>
<td>if FILE exists, display everything between
        if_existing and the matching $endif. The optional second
        parameter checks for FILE containing the specified string
        and prints everything between $if_existing and the matching
        $endif. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">if_gw</td>
<td align="center"></td>
<td>if there is at least one default gateway, display
        everything between $if_gw and the matching $endif 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">if_match</td>
<td align="center">expression</td>
<td>Evaluates the given boolean expression, printing
        everything between $if_match and the matching $endif
        depending on whether the evaluation returns true or not.
        Valid expressions consist of a left side, an operator and a
        right side. Left and right sides are being parsed for
        contained text objects before evaluation. Recognised left
        and right side types are: 
        <ul>
<li>
            <strong>double</strong> - 
	Argument consists of only
            digits and a single dot.</li>
<li>
            <strong>long</strong> - 
	Argument consists of only
            digits.</li>
<li>
            <strong>string</strong> - 
	Argument is enclosed in
            quotation marks (")</li>
</ul>Valid operands are: '&gt;', '&lt;', '&gt;=',
        '&lt;=', '==', '!='. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">if_mixer_mute</td>
<td align="center">(mixer)</td>
<td>If mixer exists, display everything between
        $if_mixer_mute and the matching $endif. If no mixer is
        specified, "Vol" is used. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">if_mounted</td>
<td align="center">(mountpoint)</td>
<td>if MOUNTPOINT is mounted, display everything
        between $if_mounted and the matching $endif 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">if_mpd_playing</td>
<td align="center"></td>
<td>if mpd is playing or paused, display everything
        between $if_mpd_playing and the matching $endif 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">if_running</td>
<td align="center">(process)</td>
<td>If PROCESS is running, display everything
        between $if_running and the corresponding $else or $endif.
        Note that PROCESS may be either a full command line with
        arguments (without the directory prefix), or simply the name
        of an executable. For example, either of the following will
        be true if there is a running process with the command line
        /usr/bin/conky -u 5:
        <ul><li>
                <strong>${if_running conky -u 5}</strong> - 
	 or
                <strong>${if_running conky}</strong> - 
            </li></ul>
        It is important not to include trailing spaces. For example,
        ${if_running conky } will be false.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">if_smapi_bat_installed</td>
<td align="center">(INDEX)</td>
<td>when using smapi, if the battery with index INDEX
        is installed, display everything between
        $if_smapi_bat_installed and the matching $endif 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">if_up</td>
<td align="center">(interface)</td>
<td>if INTERFACE exists and is up, display everything
        between $if_up and the matching $endif 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">if_updatenr</td>
<td align="center">(updatenr)</td>
<td>If it's the UPDATENR-th time that conky updates,
        display everything between $if_updatenr and the matching
        $endif. The counter resets when the highest UPDATENR is
        reached. Example : "{$if_updatenr 1}foo$endif{$if_updatenr
        2}bar$endif{$if_updatenr 4}$endif" shows foo 25% of the
        time followed by bar 25% of the time followed by nothing
        the other half of the time. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">if_xmms2_connected</td>
<td align="center"></td>
<td>Display everything between $if_xmms2_connected
        and the matching $endif if xmms2 is running. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">image</td>
<td align="center">&lt;path to image&gt; (-p x,y) (-s WxH) (-n)
            (-f interval)</td>
<td>Renders an image from the path specified using
        Imlib2. Takes 4 optional arguments: a position, a size, a
        no-cache switch, and a cache flush interval. Changing the
        x,y position will move the position of the image, and
        changing the WxH will scale the image. If you specify the
        no-cache flag (-n), the image will not be cached.
        Alternately, you can specify the -f int switch to specify a
        cache flush interval for a particular image. Example:
        ${image /home/brenden/cheeseburger.jpg -p 20,20 -s 200x200}
        will render 'cheeseburger.jpg' at (20,20) scaled to 200x200
        pixels. Conky does not make any attempt to adjust the
        position (or any other formatting) of images, they are just
        rendered as per the arguments passed. The only reason
        $image is part of the conky.text section, is to allow for runtime
        modifications, through $execp $lua_parse, or some other
        method. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">imap_messages</td>
<td align="center">(args)</td>
<td>Displays the number of messages in your global
        IMAP inbox by default. You can define individual IMAP
        inboxes separately by passing arguments to this object.
        Arguments are: "host user pass [-i interval (in seconds)]
        [-f 'folder'] [-p port] [-e 'command'] [-r retries]". Default
        port is 143, default folder is 'INBOX', default interval is
        5 minutes, and default number of retries before giving up
        is 5. If the password is supplied as '*', you will be
        prompted to enter the password when Conky starts. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">imap_unseen</td>
<td align="center">(args)</td>
<td>Displays the number of unseen messages in your
        global IMAP inbox by default. You can define individual
        IMAP inboxes separately by passing arguments to this
        object. Arguments are: "host user pass [-i interval (in
        seconds)] [-f 'folder'] [-p port] [-e 'command'] [-r retries]".
        Default port is 143, default folder is 'INBOX', default
        interval is 5 minutes, and default number of retries before
        giving up is 5. If the password is supplied as '*', you
        will be prompted to enter the password when Conky starts. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">ioscheduler</td>
<td align="center">disk</td>
<td>Prints the current ioscheduler used for the given
        disk name (i.e. e.g. "hda" or "sdb") 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">kernel</td>
<td align="center"></td>
<td>Kernel version 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">version</td>
<td align="center"></td>
<td>Git version numer (DragonFly only)
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">laptop_mode</td>
<td align="center"></td>
<td>The value of /proc/sys/vm/laptop_mode 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">lines</td>
<td align="center">textfile</td>
<td>Displays the number of lines in the given file 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">loadavg</td>
<td align="center">(1|2|3)</td>
<td>System load average, 1 is for past 1 minute, 2
	for past 5 minutes and 3 for past 15 minutes. Without argument, prints
	all three values separated by whitespace.
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">loadgraph</td>
<td align="center">(height),(width) (gradient colour 1)
            (gradient colour 2) (scale) (-t) (-l)</td>
<td>Load1 average graph, similar to xload, with
        optional colours in hex, minus the #. Uses a logarithmic
        scale (to see small numbers) when you use the -l switch.
        Takes the switch '-t' to use a temperature gradient, which
        makes the gradient values change depending on the amplitude
        of a particular graph value (try it and see). 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">lua</td>
<td align="center">function_name (function parameters)</td>
<td>Executes a Lua function with given parameters,
        then prints the returned string. See also 'lua_load' on how
        to load scripts. Conky puts 'conky_' in front of
        function_name to prevent accidental calls to the wrong
        function unless you put you place 'conky_' in front of it
        yourself. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">lua_bar</td>
<td align="center">(height, width) function_name (function
            parameters)</td>
<td>Executes a Lua function with given parameters and
        draws a bar. Expects result value to be an integer between
        0 and 100. See also 'lua_load' on how to load scripts.
        Conky puts 'conky_' in front of function_name to prevent
        accidental calls to the wrong function unless you put you
        place 'conky_' in front of it yourself. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">lua_gauge</td>
<td align="center">(height, width) function_name (function
            parameters)</td>
<td>Executes a Lua function with given parameters and
        draws a gauge. Expects result value to be an integer
        between 0 and 100. See also 'lua_load' on how to load
        scripts. Conky puts 'conky_' in front of function_name to
        prevent accidental calls to the wrong function unless you
        put you place 'conky_' in front of it yourself. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">lua_graph</td>
<td align="center">function_name (height),(width) (gradient colour
            1) (gradient colour 2) (scale) (-t) (-l)</td>
<td>Executes a Lua function with and draws a graph.
        Expects result value to be any number, and by default will
        scale to show the full range. See also 'lua_load' on how to
        load scripts. Takes the switch '-t' to use a temperature
        gradient, which makes the gradient values change depending
        on the amplitude of a particular graph value (try it and
        see). Conky puts 'conky_' in front of function_name to
        prevent accidental calls to the wrong function unless you
        put you place 'conky_' in front of it yourself. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">lua_parse</td>
<td align="center">function_name (function parameters)</td>
<td>Executes a Lua function with given parameters as
        per $lua, then parses and prints the result value as per
        the syntax for the conky.text section. See also 'lua_load' on
        how to load scripts. Conky puts 'conky_' in front of
        function_name to prevent accidental calls to the wrong
        function unless you put you place 'conky_' in front of it
        yourself. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">machine</td>
<td align="center"></td>
<td>Machine, i686 for example 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">mails</td>
<td align="center">(mailbox)</td>
<td>Mail count in the specified mailbox or your mail
        spool if not. Both mbox and maildir type mailboxes are
        supported. You can use a program like fetchmail to get
        mails from some server using your favourite protocol. See
        also new_mails. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">mboxscan</td>
<td align="center">(-n number of messages to print) (-fw from
            width) (-sw subject width) mbox</td>
<td>Print a summary of recent messages in an mbox
        format mailbox. mbox parameter is the filename of the
        mailbox (can be encapsulated using '"', ie. ${mboxscan -n
        10 "/home/brenden/some box"} 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">mem</td>
<td align="center"></td>
<td>Amount of memory in use 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">memwithbuffers</td>
<td align="center"></td>
<td>Amount of memory in use, including that used by system buffers and caches
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">membar</td>
<td align="center">(height),(width)</td>
<td>Bar that shows amount of memory in use 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">memwithbuffersbar</td>
<td align="center">(height),(width)</td>
<td>Bar that shows amount of memory in use (including memory used by system buffers and caches)
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">memdirty</td>
<td align="center"></td>
<td>Amount of "dirty" memory (linux only)
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">memeasyfree</td>
<td align="center"></td>
<td>Amount of free memory including the memory that
        is very easily freed (buffers/cache) 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">memfree</td>
<td align="center"></td>
<td>Amount of free memory 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">memgauge</td>
<td align="center">(height),(width)</td>
<td>Gauge that shows amount of memory in use (see
        cpugauge) 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">memgraph</td>
<td align="center">(height),(width) (gradient colour 1) (gradient
            colour 2) (scale) (-t) (-l)</td>
<td>Memory usage graph. Uses a logarithmic scale (to
        see small numbers) when you use the -l switch. Takes the
        switch '-t' to use a temperature gradient, which makes the
        gradient values change depending on the amplitude of a
        particular graph value (try it and see). 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">memmax</td>
<td align="center"></td>
<td>Total amount of memory 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">memperc</td>
<td align="center"></td>
<td>Percentage of memory in use 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">mixer</td>
<td align="center">(device)</td>
<td>Prints the mixer value as reported by the OS.
        On Linux, this variable uses the OSS emulation, so you
        need the proper kernel module loaded.
        Default mixer is "Vol", but you can specify one of the
        available OSS controls: "Vol", "Bass", "Trebl", "Synth",
        "Pcm", "Spkr", "Line", "Mic", "CD", "Mix", "Pcm2 ", "Rec",
        "IGain", "OGain", "Line1", "Line2", "Line3", "Digital1",
        "Digital2", "Digital3", "PhoneIn", "PhoneOut", "Video",
        "Radio" and "Monitor".
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">mixerbar</td>
<td align="center">(device)</td>
<td>Displays mixer value in a bar as reported by the
        OS. See docs for $mixer for details on arguments. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">mixerl</td>
<td align="center">(device)</td>
<td>Prints the left channel mixer value as reported
        by the OS. See docs for $mixer for details on arguments. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">mixerlbar</td>
<td align="center">(device)</td>
<td>Displays the left channel mixer value in a bar as
        reported by the OS. See docs for $mixer for details on
        arguments. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">mixerr</td>
<td align="center">(device)</td>
<td>Prints the right channel mixer value as reported
        by the OS. See docs for $mixer for details on arguments. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">mixerrbar</td>
<td align="center">(device)</td>
<td>Displays the right channel mixer value in a bar
        as reported by the OS. See docs for $mixer for details on
        arguments. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">moc_album</td>
<td align="center"></td>
<td>Album of the current MOC song 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">moc_artist</td>
<td align="center"></td>
<td>Artist of the current MOC song 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">moc_bitrate</td>
<td align="center"></td>
<td>Bitrate in the current MOC song 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">moc_curtime</td>
<td align="center"></td>
<td>Current time of the current MOC song 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">moc_file</td>
<td align="center"></td>
<td>File name of the current MOC song 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">moc_rate</td>
<td align="center"></td>
<td>Rate of the current MOC song 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">moc_song</td>
<td align="center"></td>
<td>The current song name being played in MOC. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">moc_state</td>
<td align="center"></td>
<td>Current state of MOC; playing, stopped etc. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">moc_timeleft</td>
<td align="center"></td>
<td>Time left in the current MOC song 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">moc_title</td>
<td align="center"></td>
<td>Title of the current MOC song 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">moc_totaltime</td>
<td align="center"></td>
<td>Total length of the current MOC song 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">monitor</td>
<td align="center"></td>
<td>Number of the monitor on which conky is running
        or the message "Not running in X" if this is the case. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">monitor_number</td>
<td align="center"></td>
<td>Number of monitors or the message "Not running in
        X" if this is the case. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">mpd_album</td>
<td align="center"></td>
<td>Album in current MPD song 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">mpd_artist</td>
<td align="center"></td>
<td>Artist in current MPD song must be enabled at
        compile 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">mpd_albumartist</td>
<td align="center"></td>
<td>Artist of the album of the current MPD song. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">mpd_bar</td>
<td align="center">(height),(width)</td>
<td>Bar of mpd's progress 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">mpd_bitrate</td>
<td align="center"></td>
<td>Bitrate of current song 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">mpd_date</td>
<td align="center"></td>
<td>Date of current song
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">mpd_elapsed</td>
<td align="center"></td>
<td>Song's elapsed time 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">mpd_file</td>
<td align="center"></td>
<td>Prints the file name of the current MPD song 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">mpd_length</td>
<td align="center"></td>
<td>Song's length 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">mpd_name</td>
<td align="center"></td>
<td>Prints the MPD name field 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">mpd_percent</td>
<td align="center"></td>
<td>Percent of song's progress 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">mpd_random</td>
<td align="center"></td>
<td>Random status (On/Off) 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">mpd_repeat</td>
<td align="center"></td>
<td>Repeat status (On/Off) 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">mpd_smart</td>
<td align="center">(max length)</td>
<td>Prints the song name in either the form "artist -
        title" or file name, depending on whats available 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">mpd_status</td>
<td align="center"></td>
<td>Playing, stopped, et cetera. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">mpd_title</td>
<td align="center">(max length)</td>
<td>Title of current MPD song 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">mpd_track</td>
<td align="center"></td>
<td>Prints the MPD track field 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">mpd_vol</td>
<td align="center"></td>
<td>MPD's volume 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">mysql</td>
<td align="center">query</td>
<td>Shows the first field of the first row of the
        result of the query.
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">nameserver</td>
<td align="center">(index)</td>
<td>Print a nameserver from /etc/resolv.conf. Index
        starts at and defaults to 0. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">new_mails</td>
<td align="center">(mailbox)</td>
<td>Unread mail count in the specified mailbox or
        mail spool if not. Both mbox and maildir type mailboxes are
        supported. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">nodename</td>
<td align="center"></td>
<td>Hostname 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">nodename_short</td>
<td align="center"></td>
<td>Short hostname (same as 'hostname -s' shell command).
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">no_update</td>
<td align="center">text</td>
<td>Shows text and parses the vars in it, but doesn't
        update them. Use this for things that do not change while conky
        is running, like $machine, $conky_version,... By not updating
        this you can save some resources.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">nvidia</td>
<td align="center">threshold</td>
<td>Nvidia graficcard support for the XNVCtrl
        library. Each option can be shortened to the least
        significant part. Temperatures are printed as float, all
        other values as integer. 
        <ul>
<li>
		<strong>threshold</strong> - 
		The thresholdtemperature at
			which the gpu slows down
            </li>
<li>
		<strong>temp</strong> - 
		Gives the gpu current
			temperature
            </li>
<li>
                <strong>ambient</strong> - 
                Gives current air temperature near GPU
                case
            </li>
<li>
                <strong>gpufreq</strong> - 
                Gives the current gpu frequency
            </li>
<li>
                <strong>memfreq</strong> - 
                Gives the current mem frequency
            </li>
<li>
                <strong>imagequality</strong> - 
                Which imagequality should be chosen by
                OpenGL applications
            </li>
</ul>
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">offset</td>
<td align="center">(pixels)</td>
<td>Move text over by N pixels. See also $voffset. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">outlinecolor</td>
<td align="center">(color)</td>
<td>Change outline color 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pb_battery</td>
<td align="center">item</td>
<td>If running on Apple powerbook/ibook, display
        information on battery status. The item parameter
        specifies, what information to display. Exactly one item
        must be specified. Valid items are: 
        <ul>
<li>
                <strong>status</strong> - 
                Display if battery is fully charged,
                charging, discharging or absent (running on
                AC)
            </li>
<li>
                <strong>percent</strong> - 
                Display charge of battery in percent, if
                charging or discharging. Nothing will be displayed,
                if battery is fully charged or absent.
            </li>
<li>
                <strong>time</strong> - 
                Display the time remaining until the
                battery will be fully charged or discharged at
                current rate. Nothing is displayed, if battery is
                absent or if it's present but fully charged and not
                discharging.
            </li>
</ul>
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_chroot</td>
<td align="center">pid</td>
<td>Directory used as rootdirectory by the process
	(this will be "/" unless the process did a chroot syscall)
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_cmdline</td>
<td align="center">pid</td>
<td>Command line this process was invoked with
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_cwd</td>
<td align="center">pid</td>
<td>Current working directory of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_environ</td>
<td align="center">pid varname</td>
<td>Contents of a environment-var of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_environ_list</td>
<td align="center">pid</td>
<td>List of environment-vars that the process can see
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_exe</td>
<td align="center">pid</td>
<td>Path to executed command that started the process
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_nice</td>
<td align="center">pid</td>
<td>The nice value of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_openfiles</td>
<td align="center">pid</td>
<td>List of files that the process has open
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_parent</td>
<td align="center">pid</td>
<td>The pid of the parent of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_priority</td>
<td align="center">pid</td>
<td>The priority of the process (see 'priority' in "man 5 proc")
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_read</td>
<td align="center">pid</td>
<td>Total number of bytes read by the process
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_state</td>
<td align="center">pid</td>
<td>State of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_state_short</td>
<td align="center">pid</td>
<td>One of the chars in "RSDZTW" representing the state
	of the process where R is running, S is sleeping in an
	interruptible wait, D is waiting in uninterruptible disk sleep,
	Z is zombie, T is traced or stopped (on a signal), and W is paging
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_stderr</td>
<td align="center">pid</td>
<td>Filedescriptor binded to the STDERR of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_stdin</td>
<td align="center">pid</td>
<td>Filedescriptor binded to the STDIN of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_stdout</td>
<td align="center">pid</td>
<td>Filedescriptor binded to the STDOUT of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_threads</td>
<td align="center">pid</td>
<td>Number of threads in process containing this thread
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_thread_list</td>
<td align="center">pid</td>
<td>List with pid's from threads from this process
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_time_kernelmode</td>
<td align="center">pid</td>
<td>Amount of time that the process has been scheduled in kernel mode in seconds
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_time_usermode</td>
<td align="center">pid</td>
<td>Amount of time that the process has been scheduled in user mode in seconds
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_time</td>
<td align="center">pid</td>
<td>Sum of $pid_time_kernelmode and $pid_time_usermode
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_uid</td>
<td align="center">pid</td>
<td>The real uid of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_euid</td>
<td align="center">pid</td>
<td>The effective uid of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_suid</td>
<td align="center">pid</td>
<td>The saved set uid of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_fsuid</td>
<td align="center">pid</td>
<td>The file system uid of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_gid</td>
<td align="center">pid</td>
<td>The real gid of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_egid</td>
<td align="center">pid</td>
<td>The effective gid of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_sgid</td>
<td align="center">pid</td>
<td>The saved set gid of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_fsgid</td>
<td align="center">pid</td>
<td>The file system gid of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_vmpeak</td>
<td align="center">pid</td>
<td>Peak virtual memory size of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_vmsize</td>
<td align="center">pid</td>
<td>Virtual memory size of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_vmlck</td>
<td align="center">pid</td>
<td>Locked memory size of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_vmhwm</td>
<td align="center">pid</td>
<td>Peak resident set size ("high water mark") of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_vmrss</td>
<td align="center">pid</td>
<td>Resident set size of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_vmdata</td>
<td align="center">pid</td>
<td>Data segment size of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_vmstk</td>
<td align="center">pid</td>
<td>Stack segment size of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_vmexe</td>
<td align="center">pid</td>
<td>Text segment size of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_vmlib</td>
<td align="center">pid</td>
<td>Shared library code size of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pid_vmpte</td>
<td align="center">pid</td>
<td>Page table entries size of the process
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pid_write</td>
<td align="center">pid</td>
<td>Total number of bytes written by the process
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">platform</td>
<td align="center">(dev) type n (factor offset)</td>
<td>Platform sensor from sysfs (Linux 2.6). Parameter
        dev may be omitted if you have only one platform device.
        Platform type is either 'in' or 'vol' meaning voltage;
        'fan' meaning fan; 'temp' meaning temperature. Parameter n
        is number of the sensor. See /sys/bus/platform/devices/ on
        your local computer. The optional arguments 'factor' and
        'offset' allow precalculation of the raw input, which is
        being modified as follows: 'input = input * factor +
        offset'. Note that they have to be given as decimal values
        (i.e. contain at least one decimal place). 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">pop3_unseen</td>
<td align="center">(args)</td>
<td>Displays the number of unseen messages in your
        global POP3 inbox by default. You can define individual
        POP3 inboxes separately by passing arguments to this
        object. Arguments are: "host user pass [-i interval (in
        seconds)] [-p port] [-e 'command'] [-r retries]". Default
        port is 110, default interval is 5 minutes, and default
        number of retries before giving up is 5. If the password is
        supplied as '*', you will be prompted to enter the password
        when Conky starts. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">pop3_used</td>
<td align="center">(args)</td>
<td>Displays the amount of space (in MiB, 2^20) used
        in your global POP3 inbox by default. You can define
        individual POP3 inboxes separately by passing arguments to
        this object. Arguments are: "host user pass [-i interval
        (in seconds)] [-p port] [-e 'command'] [-r retries]". Default
        port is 110, default interval is 5 minutes, and default
        number of retries before giving up is 5. If the password is
        supplied as '*', you will be prompted to enter the password
        when Conky starts. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">processes</td>
<td align="center"></td>
<td>Total processes (sleeping and running) 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">read_tcp</td>
<td align="center">(host) port</td>
<td>Connects to a tcp port on a host (default is
        localhost), reads every char available at the moment and
        shows them.
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">read_udp</td>
<td align="center">(host) port</td>
<td>Connects to a udp port on a host (default is
        localhost), reads every char available at the moment and
        shows them.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">replied_mails</td>
<td align="center">(maildir)</td>
<td>Number of mails marked as replied in the
        specified mailbox or mail spool if not. Only maildir type
        mailboxes are supported, mbox type will return -1. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">rss</td>
<td align="center">uri interval_in_minutes action (num_par
            (spaces_in_front))</td>
<td>
            Download and parse RSS feeds. The interval may be
            a floating point value greater than 0, otherwise
            defaults to 15 minutes. Action may be one of the
            following: feed_title, item_title (with num par),
            item_desc (with num par) and item_titles (when using
            this action and spaces_in_front is given conky places
            that many spaces in front of each item). This object is
            threaded, and once a thread is created it can't be
            explicitly destroyed. One thread will run for each URI
            specified. You can use any protocol that Curl
            supports.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">running_processes</td>
<td align="center"></td>
<td>Running processes (not sleeping), requires Linux
        2.6 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">running_threads</td>
<td align="center"></td>
<td>Number of running (runnable) threads. Linux only.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">scroll</td>
<td align="center">(direction) length (step) text</td>
<td>Scroll 'text' by 'step' characters to the left
        or right (set 'direction' to 'left' or 'right') showing
        'length' number of characters at the same time. The text
        may also contain variables. 'step' is optional and defaults
        to 1 if not set. 'direction' is optional and defaults to left
        if not set. If a var creates output on multiple lines
        then the lines are placed behind each other separated with
        a '|'-sign. If you change the textcolor inside $scroll it
        will automatically have it's old value back at the end of
        $scroll. The end and the start of text will be separated by
        'length' number of spaces. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">seen_mails</td>
<td align="center">(maildir)</td>
<td>Number of mails marked as seen in the specified
        mailbox or mail spool if not. Only maildir type mailboxes
        are supported, mbox type will return -1. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">shadecolor</td>
<td align="center">(color)</td>
<td>Change shading color 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">smapi</td>
<td align="center">(ARGS)</td>
<td>when using smapi, display contents of the
        /sys/devices/platform/smapi directory. ARGS are either
        '(FILENAME)' or 'bat (INDEX) (FILENAME)' to display the
        corresponding files' content. This is a very raw method of
        accessing the smapi values. When available, better use one
        of the smapi_* variables instead. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">smapi_bat_bar</td>
<td align="center">(INDEX),(height),(width)</td>
<td>when using smapi, display the remaining capacity
        of the battery with index INDEX as a bar. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">smapi_bat_perc</td>
<td align="center">(INDEX)</td>
<td>when using smapi, display the remaining capacity
        in percent of the battery with index INDEX. This is a
        separate variable because it supports the 'use_spacer'
        configuration option. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">smapi_bat_power</td>
<td align="center">INDEX</td>
<td>when using smapi, display the current power of
        the battery with index INDEX in watt. This is a separate
        variable because the original read out value is being
        converted from mW. The sign of the output reflects charging
        (positive) or discharging (negative) state. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">smapi_bat_temp</td>
<td align="center">INDEX</td>
<td>when using smapi, display the current temperature
        of the battery with index INDEX in degree Celsius. This is
        a separate variable because the original read out value is
        being converted from milli degree Celsius. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">sony_fanspeed</td>
<td align="center"></td>
<td>Displays the Sony VAIO fanspeed information if
        sony-laptop kernel support is enabled. Linux only. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">stippled_hr</td>
<td align="center">(space)</td>
<td>Stippled (dashed) horizontal line 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">stock</td>
<td align="center">symbol data</td>
<td>Displays the data of a stock symbol. The following data
        is supported: adv(Average Daily Volume), ask, asksize, bid, askrt(ask realtime), bidrt(bid realtime), bookvalue, bidsize, change, commission, changert(change realtime), ahcrt(After Hours Change realtime), ds(dividend/share), ltd(Last Trade Date), tradedate, es(earnings/share), ei(error indication), epsecy(EPS Estimate Current Year), epseny(EPS Estimate Next Year), epsenq(EPS Estimate Next Quarter), floatshares, dayslow, dayshigh, 52weeklow, 52weekhigh, hgp(Holdings Gain Percent), ag(Annualized Gain), hg(Holdings Gain), hgprt(Holdings Gain Percent realtime), hgrt(Holdings Gain realtime), moreinfo, obrt(Order Book realtime), mc(Market Capitalization), mcrt(Market Cap realtime), ebitda, c52wlow(Change From 52-week Low), pc52wlow(Percent Change From 52-week Low), cprt(change percent realtime), lts(Last Trade Size), c52whigh(Change from 52-week high), pc52whigh(percent change from 52-week high), ltp(last trade price), hl(high limit), ll(low limit), dr(day's range), drrt(day's range realtime), 50ma(50-day Moving Average), 200ma(200-day Moving Average), c200ma(Change From 200-day Moving Average), pc200ma(Percent Change From 200-day Moving Average), c50ma(Change From 50-day Moving Average), pc50ma(Percent Change From 50-day Moving Average), name, notes, open, pc(previous close), pricepaid, cip(change in percent), ps(price/sales), pb(price/book), edv(Ex-Dividend Date), per(P/E Ratio), dpd(Dividend Pay Date), perrt(P/E Ratio realtime), pegr(PEG Ratio), pepsecy(Price/EPS Estimate Current Year), pepseny(Price/EPS Estimate Next Year), symbol, sharesowned, shortratio, ltt(Last Trade Time), tradelinks, tt(Ticker Trend), 1ytp(1 yr Target Price), volume, hv(Holdings Value), hvrt(Holdings Value realtime), 52weekrange, dvc(Day's Value Change), dvcrt(Day's Value Change realtime), se(Stock Exchange), dy(Dividend Yield)
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">swap</td>
<td align="center"></td>
<td>Amount of swap in use 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">swapbar</td>
<td align="center">(height),(width)</td>
<td>Bar that shows amount of swap in use 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">swapfree</td>
<td align="center"></td>
<td>Amount of free swap 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">swapmax</td>
<td align="center"></td>
<td>Total amount of swap 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">swapperc</td>
<td align="center"></td>
<td>Percentage of swap in use 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">sysname</td>
<td align="center"></td>
<td>System name, Linux for example 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">tab</td>
<td align="center">(width, (start))</td>
<td>Puts a tab of the specified width, starting from
        column 'start'. The unit is pixels for both arguments. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">tail</td>
<td align="center">logfile lines (next_check)</td>
<td>Displays last N lines of supplied text file. The
        file is checked every 'next_check' update. If next_check is
        not supplied, Conky defaults to 2. Max of 30 lines can be
        displayed, or until the text buffer is filled. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">tcp_ping</td>
<td align="center">host (port)</td>
<td>Displays the number of microseconds it takes to
        get a reply on a ping to to tcp 'port' on 'host'. 'port' is optional
        and has 80 as default. This works on both open and closed
        ports, just make sure that the port is not behind a firewall or you
        will get 'down' as answer. It's best to test a closed port instead
        of an open port, you will get a quicker response.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">tcp_portmon</td>
<td align="center">port_begin port_end item (index)</td>
<td>
            <p>TCP port (both IPv6 and IPv4) monitor for
            specified local ports. Port numbers must be in
            the range 1 to 65535. Valid items are:</p>
            <ul>
<li>
                    <strong>count</strong> - 
                    Total number of connections in the
                    range
                </li>
<li>
                    <strong>rip</strong> - 
                    Remote ip address
                </li>
<li>
                    <strong>rhost</strong> - 
                    Remote host name
                </li>
<li>
                    <strong>rport</strong> - 
                    Remote port number
                </li>
<li>
                    <strong>rservice</strong> - 
                    Remote service name from
                    /etc/services
                </li>
<li>
                    <strong>lip</strong> - 
                    Local ip address
                </li>
<li>
                    <strong>lhost</strong> - 
                    Local host name
                </li>
<li>
                    <strong>lport</strong> - 
                    Local port number
                </li>
<li>
                    <strong>lservice</strong> - 
                    Local service name from
                    /etc/services
                </li>
</ul>
            <p>The connection index provides you with access to
            each connection in the port monitor. The monitor will
            return information for index values from 0 to n-1
            connections. Values higher than n-1 are simply ignored.
            For the "count" item, the connection index must be
            omitted. It is required for all other items.</p>
            <p>Examples:</p>
            <ul>
<li>
                    <strong>${tcp_portmon 6881 6999
                    count}</strong> - 
                    Displays the number of connections in
                    the bittorrent port range
                </li>
<li>
                    <strong>${tcp_portmon 22 22 rip 0}</strong> - 
                    Displays the remote host ip of the
                    first sshd connection
                </li>
<li>
                    <strong>${tcp_portmon 22 22 rip 9}</strong> - 
                    Displays the remote host ip of the
                    tenth sshd connection
                </li>
<li>
                    <strong>${tcp_portmon 1 1024 rhost
                    0}</strong> - 
                    Displays the remote host name of the
                    first connection on a privileged port
                </li>
<li>
                    <strong>${tcp_portmon 1 1024 rport
                    4}</strong> - 
                    Displays the remote host port of the
                    fifth connection on a privileged port
                </li>
<li>
                    <strong>${tcp_portmon 1 65535 lservice
                    14}</strong> - 
                    Displays the local service name of the
                    fifteenth connection in the range of all
                    ports
                </li>
</ul>
            <p>Note that port monitor variables which share the
            same port range actually refer to the same monitor, so
            many references to a single port range for different
            items and different indexes all use the same monitor
            internally. In other words, the program avoids creating
            redundant monitors.</p>
        </td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">templateN</td>
<td align="center">(arg1)</td>
<td>
            <p>Evaluate the content of the templateN
            configuration variable (where N is a value between 0
            and 9, inclusively), applying substitutions as
            described in the documentation of the corresponding
            configuration variable. The number of arguments is
            optional, but must match the highest referred index in
            the template. You can use the same special sequences in
            each argument as the ones valid for a template
            definition, e.g. to allow an argument to contain a
            whitespace. Also simple nesting of templates is
            possible this way.</p>
            <p>Here are some examples of template
            definitions, note they are placed between [[ ... ]] instead of ' ... ':</p>
            <ul>
<li>template0 = [[$\1\2]]</li>
<li>template1 = [[\1: ${fs_used \2} / ${fs_size
                \2}]]</li>
<li>template2 = [[\1 \2]]</li>
</ul>
            <p>The following list shows sample usage of the
            templates defined above, with the equivalent syntax
            when not using any template at all:</p>
            
                
                    
                        
                            using template
                            same without template
                        
                    
                    
                        
                            ${template0 node name}
                            $nodename
                        
                        
                            ${template1 root /}
                            root: ${fs_free /} / ${fs_size
                            /}
                        
                        
                            
                                ${template1
                                ${template2\ disk\ root}
                                /}
                            
                            
                                disk root:
                                ${fs_free /} / ${fs_size
                                /}
                            
                        
                    
                
            
        </td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">texeci</td>
<td align="center">interval</td>
<td>Runs a command at an interval inside a thread and
        displays the output. Same as $execi, except the command is
        run inside a thread. Use this if you have a slow script to
        keep Conky updating. You should make the interval slightly
        longer than the time it takes your script to execute. For
        example, if you have a script that take 5 seconds to
        execute, you should make the interval at least 6 seconds.
        See also $execi. This object will clean up the thread when
        it is destroyed, so it can safely be used in a nested
        fashion, though it may not produce the desired behaviour if
        used this way.
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">texecpi</td>
<td align="center">interval</td>
<td>Same as execpi, except the command is run inside
        a thread.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">threads</td>
<td align="center"></td>
<td>Total threads
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">time</td>
<td align="center">(format)</td>
<td>Local time, see man strftime to get more
        information about format 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">to_bytes</td>
<td align="center">size</td>
<td>If 'size' is a number followed by a size-unit
        (kilobyte,mb,GiB,...) then it converts the size to bytes
        and shows it without unit, otherwise it just shows 'size'. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">top</td>
<td align="center">type num</td>
<td>This takes arguments in the form:top (name)
        (number) Basically, processes are ranked from highest to
        lowest in terms of cpu usage, which is what (num)
        represents. The types are: "name", "pid", "cpu", "mem",
        "mem_res", "mem_vsize", "time", "uid", "user", "io_perc", "io_read" and
        "io_write". There can be a max of 10 processes listed. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">top_io</td>
<td align="center">type num</td>
<td>Same as top, except sorted by the amount of I/O
        the process has done during the update interval 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">top_mem</td>
<td align="center">type num</td>
<td>Same as top, except sorted by mem usage instead
        of cpu 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">top_time</td>
<td align="center">type num</td>
<td>Same as top, except sorted by total CPU time
        instead of current CPU usage 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">totaldown</td>
<td align="center">(net)</td>
<td>Total download, overflows at 4 GB on Linux with
        32-bit arch and there doesn't seem to be a way to know how
        many times it has already done that before conky has
        started. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">totalup</td>
<td align="center">(net)</td>
<td>Total upload, this one too, may overflow 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">trashed_mails</td>
<td align="center">(maildir)</td>
<td>Number of mails marked as trashed in the
        specified mailbox or mail spool if not. Only maildir type
        mailboxes are supported, mbox type will return -1. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">tztime</td>
<td align="center">(timezone (format))</td>
<td>Local time for specified timezone, see man
        strftime to get more information about format. The timezone
        argument is specified in similar fashion as TZ environment
        variable. For hints, look in /usr/share/zoneinfo. e.g.
        US/Pacific, Europe/Zurich, etc. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">gid_name</td>
<td align="center">gid</td>
<td>Name of group with this gid
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">uid_name</td>
<td align="center">uid</td>
<td>Username of user with this uid
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">unflagged_mails</td>
<td align="center">(maildir)</td>
<td>Number of mails not marked as flagged in the
        specified mailbox or mail spool if not. Only maildir type
        mailboxes are supported, mbox type will return -1. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">unforwarded_mails</td>
<td align="center">(maildir)</td>
<td>Number of mails not marked as forwarded in the
        specified mailbox or mail spool if not. Only maildir type
        mailboxes are supported, mbox type will return -1. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">unreplied_mails</td>
<td align="center">(maildir)</td>
<td>Number of mails not marked as replied in the
        specified mailbox or mail spool if not. Only maildir type
        mailboxes are supported, mbox type will return -1. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">unseen_mails</td>
<td align="center">(maildir)</td>
<td>Number of new or unseen mails in the specified
        mailbox or mail spool if not. Only maildir type mailboxes
        are supported, mbox type will return -1. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">updates</td>
<td align="center">Number of updates</td>
<td>for debugging 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">upspeed</td>
<td align="center">(net)</td>
<td>Upload speed in suitable IEC units 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">upspeedf</td>
<td align="center">(net)</td>
<td>Upload speed in KiB with one decimal 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">upspeedgraph</td>
<td align="center">(netdev) (height),(width) (gradient colour 1)
            (gradient colour 2) (scale) (-t) (-l)</td>
<td>Upload speed graph, colours defined in hex, minus
        the #. If scale is non-zero, it becomes the scale for the
        graph. Uses a logarithmic scale (to see small numbers) when
        you use the -l switch. Takes the switch '-t' to use a
        temperature gradient, which makes the gradient values
        change depending on the amplitude of a particular graph
        value (try it and see). 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">uptime</td>
<td align="center"></td>
<td>Uptime 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">uptime_short</td>
<td align="center"></td>
<td>Uptime in a shorter format 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">user_names</td>
<td align="center"></td>
<td>Lists the names of the users logged in 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">user_number</td>
<td align="center"></td>
<td>Number of users logged in 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">user_terms</td>
<td align="center"></td>
<td>Lists the consoles in use 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">user_times</td>
<td align="center"></td>
<td>Lists how long users have been logged in for 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">user_time</td>
<td align="center">console</td>
<td>Lists how long the user for the given console has been
        logged in for
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">utime</td>
<td align="center">(format)</td>
<td>Display time in UTC (universal coordinate time). 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">v6addrs</td>
<td align="center">(-n) (-s) (interface)</td>
<td>IPv6 addresses for an interface, followed by
        netmask if -n is specified and scope with -s. Scopes are
        Global(G), Host-local(H), Link-local(L), Site-local(S), Compat(C)
        and Unspecified(/). Linux only.
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">voffset</td>
<td align="center">(pixels)</td>
<td>Change vertical offset by N pixels. Negative
        values will cause text to overlap. See also $offset. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">voltage_mv</td>
<td align="center">(n)</td>
<td>Returns CPU #n's voltage in mV. CPUs are counted
        from 1. If omitted, the parameter defaults to 1. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">voltage_v</td>
<td align="center">(n)</td>
<td>Returns CPU #n's voltage in V. CPUs are counted
        from 1. If omitted, the parameter defaults to 1. 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">weather</td>
<td align="center">URI locID data_type
            (interval_in_minutes)</td>
<td>
            <p>Download, parse and display METAR data.</p>
            <p>For the 'URI', there are two
            possibilities:</p>
            <ul>
<li>http://weather.noaa.gov/pub/data/observations/metar/stations/ (data no longer available, only accepted by versions 1.10.4 and earlier)</li>
<li>http://tgftp.nws.noaa.gov/data/observations/metar/stations/ (only accepted by versions 1.10.5 and later)</li>
                
<li>http://xoap.weather.com/weather/local/</li>
</ul>
            <p>The first ones are free to use but the weather.com one
            requires you to register and obtain your partner ID and
            license key. These two must be written, separated by a
            space, into a file called .xoaprc which needs to be
            placed into your home directory.</p>
            <p>'locID' must be a valid location identifier for
            the required uri. For the NOAA sites this must be a
            valid ICAO (see for instance
            https://pilotweb.nas.faa.gov/qryhtml/icao/). For the
            weather.com site this must be a valid location ID (see
            for instance
            http://aspnetresources.com/tools/locid.aspx).</p>
            <p>'data_type' must be one of the following:</p>
            <ul>
<li>
                    <strong>last_update</strong> - 
                    <p>The date and time stamp of the data.
                    The result depends on the URI used. For the
                    NOAA site it is date (yyyy/mm/dd) and UTC time.
                    For the weather.com one it is date
                    ([m]m/[d]d/yy) and Local Time of the
                    station.</p>
                </li>
<li>
                    <strong>temperature</strong> - 
					<p>Air temperature (you can use the
                    'temperature_unit' config setting to change
					units)</p>
                </li>
<li>
                    <strong>cloud_cover</strong> - 
                    <p>The highest cloud cover status</p>
                </li>
<li>
                    <strong>pressure</strong> - 
                    <p>Air pressure in millibar</p>
                </li>
<li>
                    <strong>wind_speed</strong> - 
                    <p>Wind speed in km/h</p>
                </li>
<li>
                    <strong>wind_dir</strong> - 
                    <p>Wind direction</p>
                </li>
<li>
                    <strong>wind_dir_DEG</strong> - 
                    <p>Compass wind direction</p>
                </li>
<li>
                    <strong>humidity</strong> - 
                    <p>Relative humidity in %</p>
                </li>
<li>
                    <strong>weather</strong> - 
                    <p>Any relevant weather event (rain, snow,
                    etc.). This is not used if you are querying the
                    weather.com site since this data is aggregated
                    into the cloud_cover one</p>
                </li>
<li>
                    <strong>icon</strong> - 
                    <p>Weather icon (only for
                    www.weather.com). Can be used together with the
                    icon kit provided upon registering to their
                    service.</p>
                </li>
</ul>
            <p>'delay_in_minutes' (optional, default 30) cannot
            be less than 30 minutes.</p>
            <p>This object is threaded, and once a thread is
            created it can't be explicitly destroyed. One thread
            will run for each URI specified.</p>
            <p>Note that these variables are still EXPERIMENTAL
            and can be subject to many future changes.</p>
        </td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">weather_forecast</td>
<td align="center">URI locID day data_type
            (interval_in_minutes)</td>
<td>
            <p>Download, parse and display weather forecast data
	    for a given day (daytime only).</p>
            <p>For the 'URI', for the time being only
            http://xoap.weather.com/weather/local/ is
	    supported. See 'weather' above for details of usage</p>
            <p>'locID', see 'weather' above.</p>
            <p>'day' is a number from 0 (today) to 4 (3 days
            after tomorrow).</p>
            <p>'data_type' must be one of the following:</p>
            <ul>
<li>
                    <strong>day</strong> - 
					Day of the week
				</li>
<li>
                    <strong>date</strong> - 
					Date, in the form MMM DD (ie. Jul 14)
				</li>
<li>
                    <strong>low</strong> - 
					Minimun temperature (you can use the
                    'temperature_unit' config setting to change
                    units)
				</li>
<li>
                    <strong>hi</strong> - 
					Maximum temperature (you can use the
                    'temperature_unit' config setting to change
                    units)
				</li>
<li>
                    <strong>icon</strong> - 
                    Weather icon. Can be used together with the
                    icon kit provided upon registering to the weather.com
                    service
				</li>
<li>
                    <strong>forecast</strong> - 
                    Weather forecast (sunny, rainy, etc.)
				</li>
<li>
                    <strong>wind_speed</strong> - 
                    Wind speed in km/h
                </li>
<li>
                    <strong>wind_dir</strong> - 
                    Wind direction
                </li>
<li>
                    <strong>wind_dir_DEG</strong> - 
                    Compass wind direction
                </li>
<li>
                    <strong>humidity</strong> - 
                    Relative humidity in %
                </li>
<li>
                    <strong>precipitation</strong> - 
                    Probability of having a
					precipitation (in %)
                </li>
</ul>
            <p>'delay_in_minutes' (optional, default 210) cannot
            be lower than 210 min.</p>
            <p>This object is threaded, and once a thread is
            created it can't be explicitly destroyed. One thread
            will run for each URI specified. You can use any
            protocol that Curl supports.</p>
            <p>Note that these variables are still EXPERIMENTAL
            and can be subject to many future changes.</p>
	</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">wireless_ap</td>
<td align="center">(net)</td>
<td>Wireless access point MAC address (Linux only) 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">wireless_bitrate</td>
<td align="center">(net)</td>
<td>Wireless bitrate (ie 11 Mb/s) (Linux only) 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">wireless_channel</td>
<td align="center">(net)</td>
<td>WLAN channel on which device 'net' is listening (Linux only)
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">wireless_essid</td>
<td align="center">(net)</td>
<td>Wireless access point ESSID (Linux only) 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">wireless_freq</td>
<td align="center">(net)</td>
<td>Frequency on which device 'net' is listening (Linux only)
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">wireless_link_bar</td>
<td align="center">(height),(width) (net)</td>
<td>Wireless link quality bar (Linux only) 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">wireless_link_qual</td>
<td align="center">(net)</td>
<td>Wireless link quality (Linux only) 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">wireless_link_qual_max</td>
<td align="center">(net)</td>
<td>Wireless link quality maximum value (Linux only) 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">wireless_link_qual_perc</td>
<td align="center">(net)</td>
<td>Wireless link quality in percents (Linux only) 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">wireless_mode</td>
<td align="center">(net)</td>
<td>Wireless mode (Managed/Ad-Hoc/Master) (Linux
        only) 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">words</td>
<td align="center">textfile</td>
<td>Displays the number of words in the given file 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">xmms2_album</td>
<td align="center"></td>
<td>Album in current XMMS2 song 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">xmms2_artist</td>
<td align="center"></td>
<td>Artist in current XMMS2 song 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">xmms2_bar</td>
<td align="center">(height),(width)</td>
<td>Bar of XMMS2's progress 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">xmms2_bitrate</td>
<td align="center"></td>
<td>Bitrate of current song 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">xmms2_comment</td>
<td align="center"></td>
<td>Comment in current XMMS2 song 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">xmms2_date</td>
<td align="center"></td>
<td>Returns song's date. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">xmms2_duration</td>
<td align="center"></td>
<td>Duration of current song 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">xmms2_elapsed</td>
<td align="center"></td>
<td>Song's elapsed time 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">xmms2_genre</td>
<td align="center"></td>
<td>Genre in current XMMS2 song 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">xmms2_id</td>
<td align="center"></td>
<td>XMMS2 id of current song 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">xmms2_percent</td>
<td align="center"></td>
<td>Percent of song's progress 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">xmms2_playlist</td>
<td align="center"></td>
<td>Returns the XMMS2 playlist. 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">xmms2_size</td>
<td align="center"></td>
<td>Size of current song 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">xmms2_smart</td>
<td align="center"></td>
<td>Prints the song name in either the form "artist -
        title" or file name, depending on whats available 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">xmms2_status</td>
<td align="center"></td>
<td>XMMS2 status (Playing, Paused, Stopped, or
        Disconnected) 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">xmms2_timesplayed</td>
<td align="center"></td>
<td>Number of times a song was played (presumably). 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">xmms2_title</td>
<td align="center"></td>
<td>Title in current XMMS2 song 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">xmms2_tracknr</td>
<td align="center"></td>
<td>Track number in current XMMS2 song 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">xmms2_url</td>
<td align="center"></td>
<td>Full path to current song 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">num_led</td>
<td align="center"></td>
<td>Print the state of Num lock 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">caps_led</td>
<td align="center"></td>
<td>Print the state of Caps lock 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">scroll_led</td>
<td align="center"></td>
<td>Print the state of Scroll lock 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">kb_layout</td>
<td align="center"></td>
<td>The currently used keyboard layout 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">mouse_speed</td>
<td align="center"></td>
<td>The mouse speed in percentage 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">password</td>
<td align="center"></td>
<td>Generate random password of specific length, argument number of iterations to perform 
        <p></p>
</td>
</tr>
<tr bgcolor="#fffafa">
<td align="center">freq2</td>
<td align="center"></td>
<td>Returns CPU frequency in MHz (uses assembly and is cross-platform available). 
        <p></p>
</td>
</tr>
<tr bgcolor="#b4cdcd">
<td align="center">cap</td>
<td align="center"></td>
<td>Convert the first letter of each word to upper case. 
        <p></p>
</td>
</tr>
</table>

Last updated: 08/06/2018 (1.10.2)