background no
own_window yes
own_window_argb_visual yes
own_window_transparent yes
own_window_hints undecorated,below,sticky,skip_taskbar,skip_pager
out_to_console no
use_xft yes
xftfont Droid Sans Mono:pixelsize=11
update_interval 0.5
double_buffer yes
draw_shades no
draw_outline no
draw_borders no
draw_graph_borders no
default_color white
default_shade_color black
default_outline_color black
color0 white
color1 tan2
color2 9BB1C7 # azzurrino
color3 9ACD32 # YellowGreen
color4 C7B19B # marroncino
color5 C79B9B # gerbera
color6 00BFFF # DeepSkyBlue
color7 C79BC2 # orchid
color8 yellow # giallo
color9 CD5C5C # IndianRed
alignment tr
minimum_size 550 550
maximum_width 230
gap_x 10
gap_y 100

TEXT
${color3}${font Zekton:size=26}${alignc}${time %H:%M:%S}${font}

${color3}${font Zekton:size=11}${alignc}${time %A %d %B %Y}${font}${color}

${color3}

${font sans-serif:normal:size=10}$sysname $kernel $alignr ${color}$machine
${color3}dispositivo$alignr${color}$nodename
${color3}utente$alignr${color}marco
${color3}connesso da$alignr${color}$uptime


${color3}${font sans-serif:normal:size=10}${top_mem name 1}${alignr}${color}${top mem 1} %
${color3}${top_mem name 2}${alignr}${color}${top mem 2} %
${color3}${top_mem name 3}${alignr}${color}${top mem 3} %
${color3}${top_mem name 4}${alignr}${color}${top mem 4} %
${color3}${top_mem name 5}${alignr}${color}${top mem 5} %
${color3}${top_mem name 6}${alignr}${color}${top mem 6} %
${color3}${top_mem name 7}${alignr}${color}${top mem 7} %
${color3}${top_mem name 8}${alignr}${color}${top mem 8} %


${color3}${font Roboto:pixelsize=12}CPU$alignr${color}${cpu cpu0} %
${color0}${cpubar 10 cpu0}
${template0 Processors}
${color6}cpu 1  ${template1 Core\ 1} ${color}${template2}${cpu cpu1}%      ${template3}${cpubar cpu1}
${color6}cpu 2  ${template1 Core\ 2} ${color}${template2}${cpu cpu2}%      ${template3}${cpubar cpu2}
${color6}cpu 3  ${template1 Core\ 3} ${color}${template2}${cpu cpu3}%      ${template3}${cpubar cpu3}
${color6}cpu 4  ${template1 Core\ 4} ${color}${template2}${cpu cpu4}%      ${template3}${cpubar cpu4}

${color3}${font Roboto:pixelsize=12}${voffset 12}RAM$alignr${color}${memperc} %
${color6}$mem $alignc / $memmax
${color}${membar 10 }


${color3}${font Roboto:pixelsize=12}DISCO $alignr${color}${fs_used_perc /home} %
${color6}${fs_used /home} $alignc / ${fs_size /home} $alignr 
${color}${fs_bar 10 /}


${color3}SWAP${alignr}${color}${swapperc} %
${color6}${swap} $alignc / ${swapmax} $alignr ${color}
${swapbar 10}


${color3}${font sans-serif:normal:size=10}indirizzo IP $alignr ${color}${addr wlp0s20f0u3}

${font sans-serif:normal:size=10}${color3}
down ${downspeed wlp0s20f0u3}${alignr}${color9}up ${upspeed wlp0s20f0u3}

${color3}${downspeedgraph wlp0s20f0u3 22,110}${color9}${alignr}${upspeedgraph wlp0s20f0u3 22,110}

${color3}totale ${totaldown wlp0s20f0u3}${alignr}${color9}totale ${totalup wlp0s20f0u3}
