conky.config = {
	alignment = 'top_left',
	background = true,
	border_margin = '0',
	border_width = 1,
	default_color = '#ffffff',
	double_buffer = true,
	draw_outline = false,
	draw_graph_borders = false,
	draw_borders = false,
	draw_shades = false,
	gap_x = 3,
	gap_y = 32,
	maximum_width = 250,
	minimum_width = 0, minimum_height = 0,
	no_buffers = true,
	uppercase = false,
	override_utf8_locale = true,
	own_window_title = 'conky',
	own_window_color = '2D2D2D',
	own_window_type = 'desktop',
	own_window_class = 'conky',
	text_buffer_size = 8000,
	total_run_times = 0,
	update_interval = 1,
	use_xft = true,
	xftalpha = 1.0,
	font = 'Freesans:pixelsize=9',
	short_units = true,
 own_window yes
 own_window_class conky
own_window_transparent yes
 own_window_type dock
own_window_argb_visual yes
own_window_argb_value 0
 own_window_hints undecorated,below,sticky,skip_taskbar,skip_pager
 double_buffer yes
 
-- -- Lua Load -- #
	lua_load = '~/.draw_bg.lua',
	lua_draw_hook_pre = 'draw_bg',

--lua_load ~/.bargraph_small.lua
	lua_draw_hook_post = 'main_bars',

	};

conky.text = [[
#${lua conky_draw_bg}
${color cdbf9a}${font conkysymbols:size=50}${alignc 45}t
#${voffset -90}${color c1c1c1}${font SFNS Regular:pixelsize=18}${offset -45}${alignc}ARCH LINUX
${voffset -50}${color c1c1c1}${font Poky:pixelsize=12}S ${color cdbf9a}${font SFNS Regular:pixelsize=9}KERNEL VERSION ${color 1c1c1c}${stippled_hr 2}${color c1c1c1}${font PF Tempesta Five Condensed:pixelsize=8}

${color c1c1c1}${font SFNS Regular:pixelsize=9}${kernel}

${font Poky:pixelsize=12}d ${color cdbf9a}${font SFNS Regular:pixelsize=9}TIME & DATE${color 1c1c1c}${stippled_hr 2}${color c1c1c1}

${color c1c1c1}${font SFNS Regular:pixelsize=9}${time %A}
${color cdbf9a}${font SFNS Regular:pixelsize=15}${time %I:%M %P }${color c1c1c1}${font SFNS Regular:pixelsize=10}
${font SFNS Regular:pixelsize=8}${time %B %d}, ${time %G}

${font Poky:pixelsize=12}a ${color cdbf9a}${font SFNS Regular:pixelsize=9}SYSTEM DETAILS ${color 1c1c1c}${stippled_hr 2}${color c1c1c1}${font PF Tempesta Five Condensed:pixelsize=8}

DISTRO: ${alignr 10}Arch Linux

HOST: ${alignr 10}${nodename}

UPTIME: ${alignr 10}${uptime}

PROCESSES: ${alignr 10}${running_processes}

ARCHITECTURE: ${alignr 10}${machine}

PROCESSOR: ${alignr 10}${execi 100 lscpu | grep -i "model name" | cut -c 20-}

CPU LOAD: ${alignr 10}${loadavg}

CPU TEMP: ${alignr 10}${execp sensors coretemp-isa-0000 | grep 'Core 0' | cut -c16-17} °C

FAN SPEED: ${alignr 10}${execi 15 sensors | grep -i "fan1" | cut -c 14-21}

GPU TEMP: ${alignr 10}${execi 15 sensors | head -n 10 | grep -i "temp1" | cut -c 15-22}

MB TEMP: ${alignr 10}${execi 15 sensors | tail -n 15 | grep -i "temp1" | cut -c 15-22}


${color c1c1c1}${font Poky:pixelsize=12}i ${color cdbf9a}${font SFNS Regular:pixelsize=9}SYSTEM UPDATES ${color 1c1c1c}${stippled_hr 2}${color c1c1c1}${font PF Tempesta Five Condensed:pixelsize=8}

UPDATES PENDING: ${goto 90}${color cdbf9a}${color1}${execpi 3600 checkupdates | wc -l}


${color c1c1c1}${font Poky:pixelsize=12}Y ${color cdbf9a}${font SFNS Regular:pixelsize=9}WIRED NETWORK ${color 1c1c1c}${stippled_hr 2}${color c1c1c1}${font PF Tempesta Five Condensed:pixelsize=8}

SPEED UP: ${goto 90}${upspeed enp3s0}
${upspeedgraph enp3s0 15,240 cdbf9a cdbf9a}

SPEED DOWN: ${goto 90}${downspeed enp3s0}
${downspeedgraph enp3s0 15,240 cdbf9a cdbf9a}

TOTAL UP: ${goto 90}${totalup enp3s0}

TOTAL DOWN: ${goto 90}${totaldown enp3s0}

${color c1c1c1}${font Poky:pixelsize=12}H ${color cdbf9a}${font SFNS Regular:pixelsize=9}CENTRAL PPROCESSING UNIT ${color 1c1c1c}${stippled_hr 2}${color c1c1c1} 

${font PF Tempesta Five Condensed:pixelsize=8}TOTAL: ${cpu cpu0}%
    ${goto 25}  ${color 3f506b}${cpubar 5,200 cpu0}${color c1c1c1}

CORE 1: ${freq cpu1}MHz 
${font SFNS Regular:pixelsize=9}${cpu cpu1}%${goto 25} ${color 3f506b}${cpubar 5,200 cpu1}${color c1c1c1}${font PF Tempesta Five Condensed:pixelsize=8}

CORE 2: ${freq cpu2}MHz
${font SFNS Regular:pixelsize=9}${cpu cpu2}%${goto 25} ${color 3f506b}${cpubar 5,200 cpu2}${color c1c1c1}${font SFNS Regular:pixelsize=8}

CORE 3: ${freq cpu3}MHz
${font SFNS Regular:pixelsize=9}${cpu cpu3}%${goto 25} ${color 3f506b}${cpubar 5,200 cpu3}${color c1c1c1}${font SFNS Regular:pixelsize=8}

CORE 4: ${freq cpu4}MHz
${font SFNS Regular:pixelsize=9}${cpu cpu4}%${goto 25} ${color 3f506b}${cpubar 5,200 cpu4}${color c1c1c1}${font SFNS Regular:pixelsize=8}

${color c1c1c1}${font Poky:pixelsize=12}M ${color cdbf9a}${font SFNS Regular:pixelsize=9}MEMORY & USAGE ${color 1c1c1c}${stippled_hr 2}${color c1c1c1}${font PF Tempesta Five Condensed:pixelsize=8}

RANDOM ACCESS MEMORY: ${mem}/${memmax}
${font SFNS Regular:pixelsize=9}${memperc}%${font SFNS Regular:pixelsize=8}${goto 25} ${color 3f506b}${membar 5,200}${color c1c1c1}

${font SFNS Regular:pixelsize=9}${top_mem name 1}${alignr 10}${top_mem mem 1}%
${font SFNS Regular:pixelsize=9}${top_mem name 2}${alignr 10}${top_mem mem 2}%
${font SFNS Regular:pixelsize=9}${top_mem name 3}${alignr 10}${top_mem mem 3}%
${font SFNS Regular:pixelsize=9}${top_mem name 4}${alignr 10}${top_mem mem 4}%
${font SFNS Regular:pixelsize=9}${top_mem name 4}${alignr 10}${top_mem mem 5}%

${color c1c1c1}${font Poky:pixelsize=12}y ${color cdbf9a}${font SFNS Regular:pixelsize=9}DISCS & STORAGE ${color 1c1c1c}${stippled_hr 2}${color c1c1c1}${font PF Tempesta Five Condensed:pixelsize=8}

/ROOT:  ${fs_used /}/${fs_size /}
${font SFNS Regular:pixelsize=9}${fs_used_perc /}%${color 3f506b}   ${goto 25}${fs_bar 5,200 /}${font PF Tempesta Five Condensed:pixelsize=8}${color c1c1c1}

/HOME: ${fs_used /home}/${fs_free /home}
${font SFNS Regular:pixelsize=9}${fs_used_perc /home}%${color 3f506b}   ${goto 25}${fs_bar 5,200 /home}${font PF Tempesta Five Condensed:pixelsize=8}${color c1c1c1}

/MUSIC: ${fs_used /run/media/dobbie/Music}/${fs_free /run/media/dobbie/Music}
${font SFNS Regular:pixelsize=9}${fs_used_perc /run/media/dobbie/Music}% ${goto 25}${color 3f506b}${fs_bar 5,200}

${font PF Tempesta Five Condensed:pixelsize=8}${color c1c1c1}/MOVIES: ${fs_used /mnt/Movies}/${fs_free /mnt/Movies}
${font SFNS Regular:pixelsize=9}${fs_used_perc /mnt/Movies}%${color 3f506b} ${goto 25}${fs_bar 5,200 /mnt/Movies}${font PF Tempesta Five Condensed:pixelsize=8}${color c1c1c1}

/BACKUP: ${fs_used /mnt/Important}/${fs_free /mnt/Important}
${font SFNS Regular:pixelsize=9}${fs_used_perc /mnt/Important}%${color 3f506b} ${goto 25}${fs_bar 5,200 /mnt/Important}${font PF Tempesta Five Condensed:pixelsize=8}${color c1c1c1}

/BACKUP1: ${fs_used /mnt/77F3EE190BD86789}/${fs_free /mnt/77F3EE190BD86789}
${font SFNS Regular:pixelsize=9}${fs_used_perc /mnt/77F3EE190BD86789}%${color 3f506b} ${goto 25}${fs_bar 5,200 /mnt/77F3EE190BD86789}${font PF Tempesta Five Condensed:pixelsize=8}${color c1c1c1}

/BACKUP2: ${fs_used /mnt/wwn-0x5000c50015d9bbbc-part1}/${fs_free /mnt/wwn-0x5000c50015d9bbbc-part1}
${font SFNS Regular:pixelsize=9}${fs_used_perc /mnt/wwn-0x5000c50015d9bbbc-part1}%${color 3f506b} ${goto 25}${fs_bar 5,200 /mnt/wwn-0x5000c50015d9bbbc-part1}${font PF Tempesta Five Condensed:pixelsize=8}${color c1c1c1}

${color c1c1c1}${font Poky:pixelsize=12}l ${color cdbf9a}${font SFNS Regular:pixelsize=9}NOW PLAYING - AUDACIOUS ${color 1c1c1c}${stippled_hr 2}${hr 2}${color c1c1c1}${font PF Tempesta Five Condensed:pixelsize=8}

${color c1c1c1}SONG:  ${goto 50}${if_running audacious}${exec audtool --current-song-tuple-data title}
${color c1c1c1}ALBUM: ${goto 50}${if_running audacious}${exec audtool --current-song-tuple-data album}
${color c1c1c1}ARTIST: ${goto 50}${if_running audacious}${exec audtool --current-song-tuple-data artist}
${exec audtool --current-song-bitrate-kbps} kbps | ${exec audtool --current-song-length}  ${color 3f506b}${execbar expr 100 \* $(audtool --current-song-output-length-seconds) \/ $(audtool --current-song-length-seconds)}$endif
#${color c1c1c1}PLAYLIST: ${if_running audacious}${exec audtool --current-playlist}





]];
