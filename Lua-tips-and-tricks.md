These are a collection of tip and trick from issues people encountered while making Lua scripts. Feel free to expand this page!

# Tips and tricks

* Always use local variables, even if they are not in a function (except if you know what you are doing).
* Always destroy used cairo resources, eg ```cairo_xlib_surface_create, cairo_create, cairo_pattern_create_radial, ...``` as otherwise these will cause memory leaks!
* When you encouter small visually "off-by-one" errors using cairo this might be caused by the anti-aliasing which is used by default. This draws outside the area you have defined and may cause unwanted overlappings. The anti-aliasing can be turned of by using ```cairo_set_antialias(cr, CAIRO_ANTIALIAS_NONE)```.

* [Technical] Some events may trigger extra calls to the ```lua_draw_hook_pre/post``` hooks, eg. while dragging a window or when Conky windows overlap. This may be an issue if you want to store values every time conky updates since your lua script may be called more often and thus logging too much data. A work around is using the folowing function to draw, note this will only work with an ```update_interval >= 1``` because the ```os.time()``` is only accurate up to 1 second.
```
--#### Setup Global Variables ####
if tonumber(conky_parse('${updates}')) < 2 then --# don't reset these global variables when changes are made to the lua script
	previousEpoch = os.time() --# initialize previous epoch (use to prevent graph tables from being screwed up when other windows are moved across the conky window)
end

function conky_main() --# main function controls everything else
	local newEpoch = os.time()

	if previousEpoch < newEpoch then
		-- "Collect Data in Global Variables Here"
	end
	if previousEpoch < newEpoch then
		previousEpoch = newEpoch
	else
		print("Error: epoch check warning old:" .. previousEpoch .. " new:" .. newEpoch)
	end
end
```
This function was posted by arclance on the Crunchbang forums ([link](http://crunchbang.org/forums/viewtopic.php?pid=437429#p437429)) all credit goes to him. Althrough this should not be of any concering when making your own lua script using impulse (since you should not log data because the update rate is too high).
* [Technical] At launch Conky will call its lua hooks twice, as the issue stated above, this might cause problems when logging data in lua. A simple solution is using ```if tonumber(conky_parse('${updates}')) < 2 then return end``` at the top of the drawing function. Althrough this should not be a concern for lua scripts which use the impulse library it is worth knowing.

Usefull Conky Lua sites (to learn from, or get code from): [Mr.Peachy](http://thepeachyblog.blogspot.be/2010_02_01_archive.html), [wlourf](http://u-scripts.blogspot.be/2010/02/links-index.html),  [TeoBigusGeekus Weather](http://crunchbang.org/forums/viewtopic.php?id=19235) [Mr.Peachy HOW TO Lua](http://crunchbang.org/forums/viewtopic.php?id=17246) or [Conky Archive](http://crunchbang.org/forums/viewtopic.php?id=33811)
Collection of python scripts for Conky: [Conky Companions](https://launchpad.net/~conky-companions/+archive/ubuntu/ppa) (abandoned)

***

Great places for help are: [**Crunchbang fourms**](http://crunchbang.org/forums/viewforum.php?id=8), [Ubuntu forums](https://ubuntuforums.org/showthread.php?t=281865) or [Arch forums](https://bbs.archlinux.org/viewtopic.php?id=39906) and don't forget you can post your configs on:  [deviantArt](https://www.deviantart.com/) so other people can browse and download them!