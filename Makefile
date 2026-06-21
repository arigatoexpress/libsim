.PHONY: install test eval lint run docker
install:  ; pip install -e ".[dev]"
test:     ; python -m pytest -q
eval:     ; python evals/eval_sim.py
lint:     ; ruff check .
run:      ; python -m src
docker:   ; docker build -t libsim . && docker run --rm libsim
