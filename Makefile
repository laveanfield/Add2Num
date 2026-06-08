.PHONY: test coverage clean

test:
	SUM_IMPL=sum  pytest tests/test_add.py -v --durations=0
	SUM_IMPL=sum1 pytest tests/test_add.py -v --durations=0
	SUM_IMPL=sum2 pytest tests/test_add.py -v --durations=0

coverage:
	SUM_IMPL=sum  coverage run --data-file=.coverage.sum  -m pytest tests/test_add.py
	SUM_IMPL=sum1 coverage run --data-file=.coverage.sum1 -m pytest tests/test_add.py
	SUM_IMPL=sum2 coverage run --data-file=.coverage.sum2 -m pytest tests/test_add.py
	coverage combine .coverage.sum .coverage.sum1 .coverage.sum2
	coverage report -m
	coverage html

clean:
	rm -f .coverage .coverage.*
	rm -rf htmlcov/