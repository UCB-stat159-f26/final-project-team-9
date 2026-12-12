.PHONY: env all

env:
	conda env update -f environment.yml --prune

all:
	find . -name "*.ipynb" -not -path "*/.ipynb_checkpoints/*" -print0 | xargs -0 -n1 jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=600