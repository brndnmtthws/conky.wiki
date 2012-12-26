SHELL := /bin/bash

all:
	@echo "Create a thumbnail:"
	@echo "   make <dir>/screenshot-thumb.png"
	@echo "Create all thumbnails:"
	@echo "   make thumbs"

%/screenshot-thumb.png: %/screenshot.png
	convert -type palette -bordercolor "#CCCCCC" -border 3 -resize 40% $< png8:$@

thumbs:
	@for i in $$(find -name screenshot.png -printf '%P\n'); do \
	    $(MAKE) $${i%%.png}-thumb.png; \
	done

markdown:
	@for i in $$(find -type d -printf '%P\n'); do \
	    echo \#\#\# $$i; \
	    echo "[![screenshot](configs/$$i/screenshot-thumb.png)](configs/$$i/screenshot.png)" ; \
	    for j in $$(find $$i -type f -not -name '*.png'); do \
	        echo "* [$$(basename $$j)](configs/$$j)" ;\
	    done ;\
	    echo ;\
	done

clean-thumbs:
	@find -name screenshot-thumb.png | xargs rm -v
