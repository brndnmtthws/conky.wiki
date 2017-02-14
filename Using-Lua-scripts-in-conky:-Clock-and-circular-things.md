# Using Lua scripts in conky (Part 12)
```lua
-- TODO: spell/grammar check and polish
```
---

## Clock and circular things
### Part 1

In this section I'm going to go through the code to get an analogue style clock in conky

And as always to start with you need to think about what you want it to look like...

Let's keep it simple and have a thin white circle on the outside, 
marks for the positions of the hours around the face just on the inside of the circle
     marks will be short white lines
3 hands, hours and minutes in white
     keeping with convention in terms of hand sizes
     second hand in red
     also keeping with convention in the order in which you see the hands

Let's thing about some of the specifics.

we want to be able to configure clock total diameter
      and set the line width for the outline
we want to be able to configure the shape and size of the hands
      set length for all hands
      we will be using lines to draw the hands so we want to be able to set the end cap type
              see here [Cairo Manual Line Caps](http://cairographics.org/samples/set_line_cap/)
we want to be able to configure the size of the hour marks and their caps

we can draw a circle easy enough
and we will start that in the main function
and we can start to separate our settings from our drawing code

```lua
function conky_main
--main function setup lines ##########
##########################
--CLOCK SETTINGS
clock_radius=60
clock_centerx=100
clock_centery=100
--set border options
clock_border_width=2
--set color and alpha for clock border
cbr,cbg,cbb,cba=1,1,1,1--full opaque white

--DRAWING CODE
cairo_set_source_rgba (cr,cbr,cbg,cbb,cba)
cairo_set_line_width (cr,clock_border_width)
cairo_arc (clock_centerx,clock_centery,clock_radius,0,2*math,pi)
cairo_stroke (cr)
##########################
--main function close out lines
end--of main function
```

**OOPS** try the above code and you get this error

_usually best to `killall conky` before you go hunting the error down_

```
Conky: llua_do_call: function conky_main execution failed: /home/benjamin/lua/codetest.lua:24: attempt to perform arithmetic on global 'math' (a table value)
```
look at line 24 which in my script is this `cairo_arc (clock_centerx,clock_centery,clock_radius,0,2*math,pi)`

and the error tells me it has something to do with the "math" part
i put in a comma math**,**pi when it should have been a period math**.**pi

ok...fixed, fire it up again! ....
```
Conky: llua_do_call: function conky_main execution failed: /home/benjamin/lua/codetest.lua:24: error in function 'cairo_arc'.
     argument #1 is 'number'; '_cairo' expected.
```
doh! KFC (killall conky and restart)
look at line 24 again... `cairo_arc (clock_centerx,clock_centery,clock_radius,0,2*math.pi)`

yes, as the error said i had not put in the "cr" as the first entry in the curved brackets
should be like this `cairo_arc (cr,clock_centerx,clock_centery,clock_radius,0,2*math.pi)`

fixed... fire it up!  success!  i have a white circle 
the amended code...
```
function conky_main
--main function setup lines ####################################
--CLOCK SETTINGS
clock_radius=60
clock_centerx=100
clock_centery=100
--set border options
clock_border_width=2
--set color and alpha for clock border
cbr,cbg,cbb,cba=1,1,1,1--full opaque white

--DRAWING CODE
cairo_set_source_rgba (cr,cbr,cbg,cbb,cba)
cairo_set_line_width (cr,clock_border_width)
cairo_arc (cr,clock_centerx,clock_centery,clock_radius,0,2*math.pi)
cairo_stroke (cr)
--main function close out lines ##########################
end--of main function
```

**NEXT** let's get our hour marks in there. I think its easiest to get the static things done first.

We want our marks to look like the kind of marks you would see on a real analogue clock
as if they were radiating out from the middle of the circle to the edges (like this
[clock template](http://www.clker.com/clipart-clock-face-no-hands-.html)).

**THIS** is how we are going to do it
I use this bit of code **A LOT**. What it does is allow you to specify a center point and a radius and then calculates for you the coordinates of any point, defined by degrees, around that circle

I like to use the the code like this
```lua
point=(math.pi/180)*degree
x=0+radius*(math.sin(point))
y=0-radius*(math.cos(point))
```
in which case you then have to add on the x and y values it calculates to your existing center coordinates.

we are going to use the line drawing command for our marks so we need a start point and an end point
and to get those points we need to think about a few things...

we have an outer radius for our clock of 60
how close to the outside circle do we want out marks to come?
how long do we want our marks to be in total?
how thick do we want our marks to be?
how do we want the ends of our marks to look?

we need to add to our settings...
```
--gap from clock border to hour marks
b_to_m=5
--set mark length
m_length=10
--set mark line width
m_width=3
--set mark line cap type
m_cap=CAIRO_LINE_CAP_ROUND
--set mark color and alpha,red blue green alpha
mr,mg,mb,ma=1,1,1,1--opaque white
```

then lets think about how to draw these marks.

since we want our marks to end 5 pixels before the border we can imagine a circle that encompasses the outer points of all our marks

in our drawing code section we can start doing some calculations
```
--calculate mark outer radius
m_end_rad=clock_radius-b_to_m
```
m_end_rad=60-5 = 55 and that is the radius of where all our marks will end

to calculate the radius of the circle from which the lines will start we can do this
```
--calculate mark start radius
m_start_rad=m_end_rad-m_length
```
m_start_rad=55-10 = 45

**SO** lets just think about th 12'o clock mark

it will start 45 pixels straight up from the center point of our circle, be drawn vertically for 10 pixels and end at a point 55 pixels straight up from the clock center

it would be pretty straightforward to just punch in these numbers to `cairo_move_to` and `cairo_line_to`
but try punching in the numbers for the 1 or 2 o'clock mark and things get a little more tricky :)

we are going to use our point finding code to do the hard math for us!

again, just for the 12 o'clock mark, which occurs at 360 or 0 degrees whichever you want to use
```
--calculate end and start radius for marks
m_end_rad=clock_radius-b_to_m
m_start_rad=m_end_rad-m_length
--calculate start point for 12 oclock mark
radius=m_start_rad
point=(math.pi/180)*0
x=0+radius*(math.sin(point))
y=0-radius*(math.cos(point))
--set start point for line
cairo_move_to (cr,clock_centerx+x,clock_centery+y)
--calculate end point for 12 oclock mark
radius=m_end_rad
point=(math.pi/180)*0
x=0+radius*(math.sin(point))
y=0-radius*(math.cos(point))
--set path for line
cairo_line_to (cr,clock_centerx+x,clock_centery+y)
--set line cap type
cairo_set_line_cap  (cr, m_cap)
--set line width
cairo_set_line_width (cr,m_width)
--set color and alpha for marks
cairo_set_source_rgba (cr,mr,mg,mb,ma)
--draw the line
cairo_stroke (cr)
```

seems like a lot of code to draw a little line :) and we still need 11 more marks!

we could just copy and paste the code 11 more times, editing the degrees values to get each mark...

**BUT** whenever you have a situation where your thinking about repeating code a number of times think **FOR LOOP**

we need 12 marks, and that tells us that we will start our for loop like this: `for i=1,12 do`


I'm a stickler for making my code as efficient as i can, so before i go ahead and stick everything inside my for loop, im going to look through the code an see what i can put outside of the loop..

in this case i can put all the setup lines: width,cap,color before the loop begins
no point in calling each one of those commands 12 times
also we only need to calculate our end and start radius once

the next thing is to think about how the changing value of "i" within the loop will be used
and in this case the value of "i" will be used in a calculation to get the degrees for each mark

we have these lines dealing with degrees: `point=(math.pi/180)*0`


we know that there are 360 degrees in a circle, we want 12 equally spaced marks so each mark will be 360/12 = 30 ... so that each mark will be 30 degrees around the circle from the previous mark

inside out for loop we will apply "i" like this: `point=(math.pi/180)*((i-1)*30)`

so when i=1, degrees will be 0*30=0 and thats out 12 oclock
when i=2, degrees will be 1*30=30 and thats our 1 oclock mark
when i=3, degrees will be 2*30=60 and that is out 2 oclock mark
and so on...

remember that we need to apply this code in 2 positions, one to set degrees to get the start points, one to set degrees to set the end points

**SO**
```lua
--stuff that can be moved outside of the loop, needs only be set once
--calculate end and start radius for marks
m_end_rad=clock_radius-b_to_m
m_start_rad=m_end_rad-m_length
--set line cap type
cairo_set_line_cap  (cr, m_cap)
--set line width
cairo_set_line_width (cr,m_width)
--set color and alpha for marks
cairo_set_source_rgba (cr,mr,mg,mb,ma)
--start for loop
for i=1,12 do
--drawing code uisng the value of i to calculate degrees
--calculate start point for 12 oclock mark
radius=m_start_rad
point=(math.pi/180)*((i-1)*30)
x=0+radius*(math.sin(point))
y=0-radius*(math.cos(point))
--set start point for line
cairo_move_to (cr,clock_centerx+x,clock_centery+y)
--calculate end point for 12 oclock mark
radius=m_end_rad
point=(math.pi/180)*((i-1)*30)
x=0+radius*(math.sin(point))
y=0-radius*(math.cos(point))
--set path for line
cairo_line_to (cr,clock_centerx+x,clock_centery+y)
--draw the line
cairo_stroke (cr)
end--of for loop
```

and there we have our marks... now you can play around with the settings till you get them the way you want them.

ill continue in part 2 with how to get the hands on the clock!

### Part 2

we have to get our hands on the clock and get them moving but the first thing we need to know is how to get the time i lua...

we could use conky parse to get the time via the conky commands for time, but there is a more direct way
i like to reference this page when working with time commands [PHP time manual](http://php.net/manual/en/function.strftime.php)

```
seconds=tonumber(os.date("%S"))
minutes=tonumber(os.date("%M"))
hours=tonumber(os.date("%I")) -- I is 12 hour clock, H is 24 hour
```

**the seconds hand**
this is the most direct hand to get going,
BUT it will also be the hand at the "front" ie it will be drawn in front of the minute and hour hands
so in terms of position in the code we will have to have our seconds hand drawn lowest down in the script

```
--seconds hand setup
--set length of seconds hand
sh_length=50
--set hand width
sh_width=1
--set hand line cap
sh_cap=CAIRO_LINE_CAP_ROUND
--set seconds hand color
shr,shg,shb,sha=1,0,0,1--fully opaque red
```

**the math...**
60 seconds to go all the way around, 360 degrees in a circle, so every second the hand will move 6 degrees

so we need to convert seconds to degrees because we are going to use the same circle point calculating code as before/.  We will draw the line of the seconds hand from the center point of the circle to the point corresponding to seconds which will be at a radius equal to the length we set the hand to be

in our drawing section we can do the math
```
--draw seconds hand
seconds=tonumber(os.date("%S"))--i'm using tonumber to make sure that the output is read as a number
sec_degs=seconds*6
--set radius we will use to calculate hand points
radius=sh_length
--set our starting line coordinates, the center of the circle
cairo_move_to (cr,clock_centerx,clock_centery)
--calculate coordinates for end of seconds hand
point=(math.pi/180)*sec_degs
x=0+radius*(math.sin(point))
y=0-radius*(math.cos(point))
--describe the line we will draw
cairo_line_to (cr,clock_centerx+x,clock_centery+y)
--set up line attributes
cairo_set_line_width (cr,sh_width)
cairo_set_source_rgba (cr,shr,shg,shb,sha)
cairo_set_line_cap  (cr, sh_cap)
cairo_stroke (cr)
```

drawing the other hands is essentially the same

```
--minues hand setup
--set length of minutes hand
mh_length=50
--set hand width
mh_width=1
--set hand line cap
mh_cap=CAIRO_LINE_CAP_ROUND
--set minute hand color
mhr,mhg,mhb,mha=1,1,1,1--fully opaque white
```

there is a little bit of additional math involved however

we want the minute hand to move every second so it moves smoothly around the clock instead of jumping from one minute to the next

so instead of dividing the 360 degrees into 60 increments of 6 degrees, will will be dividing 360 by (60*60)

360/3600=0.1... so our minute hand will move 0.1 degrees every second

we need to convert our minutes to seconds and then add on the current seconds to achieve our smooth minute hand movement

```
minutes=tonumber(os.date("%M"))
--convert minutes to seconds
m_to_s=minutes*60
--get current seconds
seconds=tonumber(os.date("%S"))
--add them together
msecs=m_to_s+seconds
--calculate degrees for the hand each second
msec_degs=msecs*0.1
--set radius we will use to calculate hand points
radius=mh_length
--set our starting line coordinates, the center of the circle
cairo_move_to (cr,clock_centerx,clock_centery)
--calculate coordinates for end of minutes hand
point=(math.pi/180)*msec_degs
x=0+radius*(math.sin(point))
y=0-radius*(math.cos(point))
--describe the line we will draw
cairo_line_to (cr,clock_centerx+x,clock_centery+y)
--set up line attributes and draw line
cairo_set_line_width (cr,mh_width)
cairo_set_source_rgba (cr,mhr,mhg,mhb,mha)
cairo_set_line_cap  (cr, mh_cap)
cairo_stroke (cr)
```

**REMEMBER**
this chink of drawing code must come BEFORE the code used to draw the seconds hand if you want the minutes hand to be drawn BEHIND the seconds hand.

Things further down in the script are drawn ontop of things higher up

so now we have 2 hands, and again you can go up to your settings and adjust till it looks how you want it

**FINALLY** the hours hand!

settings
```
--hour hand setup
--set length of hour hand
hh_length=30
--set hand width
hh_width=5
--set hand line cap
hh_cap=CAIRO_LINE_CAP_ROUND
--set hour hand color
hhr,hhg,hhb,hha=1,1,1,1--fully opaque white
```

we want our hour hand to transition nice and smoothly, moving every second

**math**
60*60*12=number of seconds in 12 hours = 43 200

360/43200= 0.00833333333 and this is how many degrees out hour hand will move every second!

we will have to add onto that the value of minutes as seconds, and the current seconds to get our smooth motion

```
hours=tonumber(os.date("%I"))--12 hour clock
--convert hours to seconds
h_to_s=hours*60*60
minutes=tonumber(os.date("%M"))
--convert minutes to seconds
m_to_s=minutes*60
--get current seconds
seconds=tonumber(os.date("%S"))
--add them all together
hsecs=h_to_s+m_to_s+seconds
--calculate degrees for the hand each second
hsec_degs=hsecs*(360/43200)--im using an equation instead of typing the calculation straight in because the result of 360/43200 gave us decimal places
--set radius we will use to calculate hand points
radius=hh_length
--set our starting line coordinates, the center of the circle
cairo_move_to (cr,clock_centerx,clock_centery)
--calculate coordinates for end of minutes hand
point=(math.pi/180)*hsec_degs
x=0+radius*(math.sin(point))
y=0-radius*(math.cos(point))
--describe the line we will draw
cairo_line_to (cr,clock_centerx+x,clock_centery+y)
--set up line attributes and draw line
cairo_set_line_width (cr,hh_width)
cairo_set_source_rgba (cr,hhr,hhg,hhb,hha)
cairo_set_line_cap  (cr, hh_cap)
cairo_stroke (cr)
```

placement of this code will determine the order in which the hands are drawn, just as with the minutes hand

here is the code all together in a functional script
```
--[[drawing a clock
in conkyrc

lua_load /path/clock.lua
lua_draw_hook_pre main
TEXT


]]

require 'cairo'

function conky_main()
if conky_window == nil then return end
local cs = cairo_xlib_surface_create(conky_window.display, conky_window.drawable, conky_window.visual, conky_window.width, conky_window.height)
cr = cairo_create(cs)
--#########################################################################################################
--CLOCK SETTINGS
clock_radius=60
clock_centerx=100
clock_centery=100
--set border options
clock_border_width=2
--set color and alpha for clock border
cbr,cbg,cbb,cba=1,1,1,1--full opaque white
--gap from clock border to hour marks
b_to_m=5
--set mark length
m_length=10
--set mark line width
m_width=3
--set mark line cap type
m_cap=CAIRO_LINE_CAP_ROUND
--set mark color and alpha,red blue green alpha
mr,mg,mb,ma=1,1,1,1--opaque white
--seconds hand setup
--set length of seconds hand
sh_length=50
--set hand width
sh_width=1
--set hand line cap
sh_cap=CAIRO_LINE_CAP_ROUND
--set seconds hand color
shr,shg,shb,sha=1,0,0,1--fully opaque red
--minues hand setup
--set length of minutes hand
mh_length=50
--set hand width
mh_width=3
--set hand line cap
mh_cap=CAIRO_LINE_CAP_ROUND
--set minute hand color
mhr,mhg,mhb,mha=1,1,1,1--fully opaque white
--hour hand setup
--set length of hour hand
hh_length=30
--set hand width
hh_width=5
--set hand line cap
hh_cap=CAIRO_LINE_CAP_ROUND
--set hour hand color
hhr,hhg,hhb,hha=1,1,1,1--fully opaque white

--DRAWING CODE
--draw border
cairo_set_source_rgba (cr,cbr,cbg,cbb,cba)
cairo_set_line_width (cr,clock_border_width)
cairo_arc (cr,clock_centerx,clock_centery,clock_radius,0,2*math.pi)
cairo_stroke (cr)
--draw marks
--stuff that can be moved outside of the loop, needs only be set once
--calculate end and start radius for marks
m_end_rad=clock_radius-b_to_m
m_start_rad=m_end_rad-m_length
--set line cap type
cairo_set_line_cap  (cr, m_cap)
--set line width
cairo_set_line_width (cr,m_width)
--set color and alpha for marks
cairo_set_source_rgba (cr,mr,mg,mb,ma)
--start for loop
for i=1,12 do
--drawing code uisng the value of i to calculate degrees
--calculate start point for 12 oclock mark
radius=m_start_rad
point=(math.pi/180)*((i-1)*30)
x=0+radius*(math.sin(point))
y=0-radius*(math.cos(point))
--set start point for line
cairo_move_to (cr,clock_centerx+x,clock_centery+y)
--calculate end point for 12 oclock mark
radius=m_end_rad
point=(math.pi/180)*((i-1)*30)
x=0+radius*(math.sin(point))
y=0-radius*(math.cos(point))
--set path for line
cairo_line_to (cr,clock_centerx+x,clock_centery+y)
--draw the line
cairo_stroke (cr)
end--of for loop

--time calculations###########################
hours=tonumber(os.date("%I"))--12 hour clock
--convert hours to seconds
h_to_s=hours*60*60
minutes=tonumber(os.date("%M"))
--convert minutes to seconds
m_to_s=minutes*60
--get current seconds
seconds=tonumber(os.date("%S"))

--draw hours hand ############################
--get hours minutes seconds as just seconds
hsecs=h_to_s+m_to_s+seconds
--calculate degrees for the hand each second
hsec_degs=hsecs*(360/(60*60*12))--im using an equation instead of typing the calculation straight in because the result of 360/43200 gave us decimal places
--set radius we will use to calculate hand points
radius=hh_length
--set our starting line coordinates, the center of the circle
cairo_move_to (cr,clock_centerx,clock_centery)
--calculate coordinates for end of minutes hand
point=(math.pi/180)*hsec_degs
x=0+radius*(math.sin(point))
y=0-radius*(math.cos(point))
--describe the line we will draw
cairo_line_to (cr,clock_centerx+x,clock_centery+y)
--set up line attributes and draw line
cairo_set_line_width (cr,hh_width)
cairo_set_source_rgba (cr,hhr,hhg,hhb,hha)
cairo_set_line_cap  (cr, hh_cap)
cairo_stroke (cr)

--draw minutes hand
--get minutes and seconds just as seconds
msecs=m_to_s+seconds
--calculate degrees for the hand each second
msec_degs=msecs*0.1
--set radius we will use to calculate hand points
radius=mh_length
--set our starting line coordinates, the center of the circle
cairo_move_to (cr,clock_centerx,clock_centery)
--calculate coordinates for end of minutes hand
point=(math.pi/180)*msec_degs
x=0+radius*(math.sin(point))
y=0-radius*(math.cos(point))
--describe the line we will draw
cairo_line_to (cr,clock_centerx+x,clock_centery+y)
--set up line attributes and draw line
cairo_set_line_width (cr,mh_width)
cairo_set_source_rgba (cr,mhr,mhg,mhb,mha)
cairo_set_line_cap  (cr, mh_cap)
cairo_stroke (cr)

--draw seconds hand #############################
--calculate degrees for the hand each second
sec_degs=seconds*6
--set radius we will use to calculate hand points
radius=sh_length
--set our starting line coordinates, the center of the circle
cairo_move_to (cr,clock_centerx,clock_centery)
--calculate coordinates for end of seconds hand
point=(math.pi/180)*sec_degs
x=0+radius*(math.sin(point))
y=0-radius*(math.cos(point))
--describe the line we will draw
cairo_line_to (cr,clock_centerx+x,clock_centery+y)
--set up line attributes
cairo_set_line_width (cr,sh_width)
cairo_set_source_rgba (cr,shr,shg,shb,sha)
cairo_set_line_cap  (cr, sh_cap)
cairo_stroke (cr)

--#########################################################################################################
cairo_destroy(cr)
cairo_surface_destroy(cs)
cr=nil
end-- end main function
```

**a couple of things to note**

im noy using the `if updates>5` check as im not anticipating using `conky_parse("${cpu}")` in this script so when you run the script the clock will pop up immediately as conky starts

**also** ive changed the code around a little bit
instead of having multiple lines getting the data for minutes and seconds, i pulled those lines from the tops of each hand drawing code and put them together in one place ahead of the hand drawing code
```
--time calculations###########################
hours=tonumber(os.date("%I"))--12 hour clock
--convert hours to seconds
h_to_s=hours*60*60
minutes=tonumber(os.date("%M"))
--convert minutes to seconds
m_to_s=minutes*60
--get current seconds
seconds=tonumber(os.date("%S"))
```

