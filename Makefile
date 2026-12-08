.PHONY: build serve quiet kill math

build:
	jekyll build

serve:
	jekyll serve --livereload --trace

quiet:
	jekyll serve --livereload --trace --quiet & disown

kill:
	pkill -f "jekyll serve"

math:
	python3 source/math/render.py
