These are a collection of tip and trick from issues people encountered while making Lua scripts. Feel free to expand this page with either technical or very practical tips and tricks!

# Tips and tricks

* Always use **local variables**, even if they are not in a function (except if you know what you are doing).
* Always destroy used cairo resources, eg ```cairo_xlib_surface_create, cairo_create, cairo_pattern_create_radial, ...``` as otherwise these will cause **memory leaks**!
* When you encounter small **visual "off-by-one" errors** using cairo this might be caused by the anti-aliasing which is used by default. This draws outside the area you have defined and may cause unwanted overlapping. The anti-aliasing can be turned of by using ```cairo_set_antialias(cr, CAIRO_ANTIALIAS_NONE)```.

* [Technical] For **optimal Cairo performance** you are more likely to obtain good performance when using a loop to, for example, draw 100 boxes, 100 circles and 100 triangles each by a separated for loop (followed by a fill) than to make a single for loop and interleave them (1 rectangle, circle and triangle at a time 100 times). This is because window drawing happens on the GPU while calculations happen on the CPU. To avoid waiting on synchronisation mixing calculations and drawings is generally a good idea (the 100 rectangles can be filled by the GPU while the 100 circles are calculated by the CPU).

* [Technical] Some events may trigger **extra calls** to the ```lua_draw_hook_pre/post``` hooks, eg. while dragging a window or when Conky windows overlap. This may be an issue if you want to store values every time conky updates since your lua script may be called more often and thus logging too much data. A work around is using the following function to draw, note this will only work with an ```update_interval >= 1``` because the ```os.time()``` is only accurate up to 1 second.
```lua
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
This function was posted by arclance on the Crunchbang forums ([link](http://crunchbang.org/forums/viewtopic.php?pid=437429#p437429)) all credit goes to him.
* [Technical] **At launch Conky will call its lua hooks twice**, as the issue stated above, this might cause problems when logging data in lua. A simple solution is using ```if tonumber(conky_parse('${updates}')) < 2 then return end``` at the top of the drawing function. 

***

Useful Conky Lua sites (to learn from, or get code from): [Mr.Peachy](http://thepeachyblog.blogspot.be/2010_02_01_archive.html), [wlourf](http://u-scripts.blogspot.be/2010/02/links-index.html),  [TeoBigusGeekus Weather](http://crunchbang.org/forums/viewtopic.php?id=19235) [Mr.Peachy HOW TO Lua](http://crunchbang.org/forums/viewtopic.php?id=17246) or [Conky Archive](http://crunchbang.org/forums/viewtopic.php?id=33811)
Collection of python scripts for Conky: [Conky Companions](https://launchpad.net/~conky-companions/+archive/ubuntu/ppa) (abandoned)