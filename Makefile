.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara1036 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara1036 demo

grafico:
	./bin/ara1036 grafico assets/grafico.svg

serve:
	./bin/ara1036 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara1036 grafico /tmp/ara1036-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1036-grafico-check.svg
	./bin/ara1036 demo > /dev/null
	./bin/ara1036 size exemplo/exemplo.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
