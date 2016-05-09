# Using Lua scripts in conky (Part 5)

---

# Making a bar meter and a circle meter

### make a cpu indicator bar

we made a line that changes length according to the reading of cpu% from conky

but to make that a bit more interesting we will make a vertical indicator bar to show cpu the bar will have a colored background and a different colored indicator it will also be resizeable through settings and placeable

so where to start?

first we need to think about the order of operations
in lua with cairo, things drawn lower down in the script will be drawn over the top of things drawn above

so we are going to have a colored background, which will need to be behind the indicator, so we need to draw the background first.

we are going to define some settings
1.  where we want the indicator to be
2. how big we want the indicator
3. the colors for our background and indicator

so our setting section might look like this
```
--SETTINGS FOR CPU INDICATOR BAR
bar_bottom_left_x= 50
bar_bottom_left_y= 200
bar_width= 30
bar_height= 100
--set bar background colors, 1,0,0,1 = fully opaque red
bar_bg_red=1
bar_bg_green=0
bar_bg_blue=0
bar_bg_alpha=1
--set indicator colors, 1,1,1,1 = fully opaque white
bar_in_red=1
bar_in_green=1
bar_in_blue=1
bar_in_alpha=1
```
we want unique names so that there is no chance of names being duplicated elsewhere in the script and overwriting our settings (i  usually have my string names tell me something about the information kept in the string).  it can be a pain to type long string names over and over again but worse when you run the script and it doesn't work as expected because a string has been overwritten 

drawing the background is then pretty simple, we will used a filled in rectangle
the only thing to note is that by asking for the _bottom coordinates_, when we come to set the height of the rectangle, our _height will be negative_ (because we are drawing up!)

we are using the rectangle function, so we don't need to specify an end cap type and we are using fill so we don't need to specify line join type or line width
```
--draw background
cairo_set_source_rgba (cr,bar_bg_red,bar_bg_green,bar_bg_blue,bar_bg_alpha)
cairo_rectangle (cr,bar_bottom_left_x,bar_bottom_left_y,bar_width,-bar_height)
cairo_fill (cr)
```
so we have a red rectangle, now we need to think about making the indicator bar first we need to get our reading into a string `value=tonumber(conky_parse("${cpu}"))`

we are going to use the string value to affect the height of the indicator bar, but we have a further complication in that we want out to be able to set indicator size in our settings part so we need some math!

if we wanted out indicator to be 100 pixels high we would just be able to substitute cpu reading for height, as cpu will give us numbers between 0 and 100

but say we wanted our indicator to be 200 pixels high or only 50 pixels high, we need to scale up or down our cpu readings so that the indicator bar grows and shrinks in the right proportions

we know our maximum value for cpu is going to be 100. We need to divide the height we want by this maximum value to get the scale right
if we set `bar_height=200`
and `max_value=100`
then 
`scale=bar_height/max_value`

scale = 2, so that for every increase of 1 in cpu % reading the bar will move an additional 2 pixels up
so at a cpu % of 100 the bar will be 200 pixels long, which is what we want

so `indicator_height=scale*value` and this is the number we plug into our rectangle drawing command

all together for the indicator
```
--draw indicator
cairo_set_source_rgba (cr,bar_in_red,bar_in_green,bar_in_blue,bar_in_alpha)--set indicator color
value=tonumber(conky_parse("${cpu}"))
max_value=100
scale=bar_height/max_value
indicator_height=scale*value
cairo_rectangle (cr,bar_bottom_left_x,bar_bottom_left_y,bar_width,-indicator_height)
cairo_fill (cr)
```
and you have a working cpu indicator bar

**NOW** what you could do is copy this code chunk over and over again, edit the settings and assign a different conky object to each instance for as many bars as you want set up some text to label each bar and your done.
**HOWEVER** there is a better and easier way to get multiple bars than copying and pasting code we can turn our indicator bar drawing code into a function but more about functions in a later part! 

### making a cpu indicator circle meter
im picking cpu as my object of choice for no other reason than it is the one that changes the most
so you get to see your handy work in action :)

making a circle meter is very similar to the bar, except we are using the output of cpu% from conky to change the angles passed to the arc drawing command

we will have a ring meter with a background ring one color and an indicator ring of a different color
we will make the ring sizeable through settings
we will have the ring show 0 cpu at the top and then as cpu increases the indicator bar will increase in size clockwise around the ring until at 100% it makes a complete circle and ends back at the top

we are going clockwise, so we will use `cairo_arc`
unlike the rectangle, we will be using `cairo_stroke` to draw our meter
so `caro_set_line_width` must be set which will give us the width of our indicator lines
setting the line cap type will have an effect on what the meter looks like
but we are not joining any lines so there is no point setting line join type

first you need to think about what kind of setting you want

a reminder of how we draw an arc `cairo_arc (cr,center_x,center_y,radius,start_angle,end_angle)`
```
--SETTINGS
--rings size
ring_center_x=200
ring_center_y=200
ring_radius=50
ring_width=20
--colors
--set background colors, 1,0,0,1 = fully opaque red
ring_bg_red=1
ring_bg_green=0
ring_bg_blue=0
ring_bg_alpha=1
--set indicator colors, 1,1,1,1 = fully opaque white
ring_in_red=1
ring_in_green=1
ring_in_blue=1
ring_in_alpha=1
--indicator value settings
value=conky_parse("${cpu}")
max_value=100
```

just as the rectangle, go ahead and draw the background ring like so
```
--draw background
cairo_set_line_width (cr,ring_width)
cairo_set_source_rgba (cr,ring_bg_red,ring_bg_green,ring_bg_blue,ring_bg_alpha)
cairo_arc (cr,ring_center_x,ring_center_y,ring_radius,0,2*math.pi)
cairo_stroke (cr)
```

**NOTE** about line_width
line width when we are drawing a circle or arc works the same way as a straight line
half the line width is drawn to one side of the base line, one half of the line width is drawn to the other side
so if you set a radius of 50 pixels and a line width of 20 pixels, then from the centre point of the circle to the inner edge of the line will only be 40 pixels
and it will be 60 pixels to the outer edge of the circle

we have a red background circle
now we have to work out how to apply the cpu% number held in the string "value" to making the indicator line move.

in this case it is the arc's end angle that will be changing relative to cpu%

again we need a bit of math to get the indicator arc moving in the right proportion

```
degrees=360
scale=degrees/max_value--ie for every 1% increase in cpu% the arc should move an additional 3.6 degrees
end_angle=value*scale
```
or i could just write `end_angle=value*(360/max_value)` 
now we can plug everything into the arc drawing command like so

```
--draw indicator
cairo_set_line_width (cr,ring_width)
end_angle=value*(360/max_value)
cairo_set_source_rgba (cr,ring_in_red,ring_in_green,ring_in_blue,ring_in_alpha)
cairo_arc (cr,ring_center_x,ring_center_y,ring_radius,0,(end_angle-90)*(math.pi/180))
cairo_stroke (cr)
```

**HUH???** if you try the above code you will notice that something doesn't quite seem right
i thought i would put this in to take a look at what to do when things go wrong :D

the first thing i tried was adding a print line to the code like this:
```
--draw indicator
cairo_set_line_width (cr,ring_width)
end_angle=value*(360/max_value)
print (end_angle)
cairo_set_source_rgba (cr,ring_in_red,ring_in_green,ring_in_blue,ring_in_alpha)
cairo_arc (cr,ring_center_x,ring_center_y,ring_radius,0,(end_angle-90)*(math.pi/180))
cairo_stroke (cr)
```
was i calculating something wrong??
so i took a look at the terminal and watched what end_angle was being calculated as
i also went to the conkyrc and put in `${cpu}` in `conky.text = [[ ... ]]` so i could watch cpu at the same time
(i could have just put `print(value, end_angle)` and gotten both value in the terminal i suppose)

but it looked as if the calculations were giving me the correct result, so it must be something in the `cairo_arc` command itself that was going wrong `cairo_arc (cr,ring_center_x,ring_center_y,ring_radius,0,(end_angle-90)*(math.pi/180))`


**it was the start angle**, which i had left at 0 
i hadn't compensated for the arc command quirk so actually my 0 line was 90 degrees further around my circle than i thought it was!

a quick modification later:
```
cairo_set_line_width (cr,ring_width)
end_angle=value*(360/max_value)
--print (end_angle)
cairo_set_source_rgba (cr,ring_in_red,ring_in_green,ring_in_blue,ring_in_alpha)
cairo_arc (cr,ring_center_x,ring_center_y,ring_radius,(-90)*(math.pi/180),(end_angle-90)*(math.pi/180))
cairo_stroke (cr)
```

and we have a circle meter

