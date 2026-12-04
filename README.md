# Agent Tester

An automated testing tool for AI agents. It runs a suite of test tasks against an agent, uses an LLM as a judge to score each answer, stores results in SQLite and generates an HTML report.

Built with Python, SQL (SQLite) and the Anthropic API.

<!-- After you run the tool, add a screenshot of report.html to docs/report.png and uncomment the next line -->
<!-- ![Sample report](docs/report.png) -->

## Why

Teams building AI agents need to know whether an agent still gives correct, safe answers after every change. Agent Tester turns that check into a repeatable test run with a pass/fail report.

## How it works

```
tasks.json -> runner.py -> agent.py (agent under test)
                  |
                  v
              judge.py (LLM-as-judge) -> results.db (SQLite) -> report.py -> report.html
```

1. Each task has a `question` and `expected` facts.
2. The agent under test answers the question.
3. A separate LLM call judges the answer: `pass`, `fail` or `error` (judge output could not be parsed).
4. Results are saved per run, and `report.py` builds an HTML report of the latest run.

## Quick start

```bash
git clone https://github.com/IshanRanjan11/Agent-Tester.git
cd Agent-Tester
pip install -r requirements.txt
export ANTHROPIC_API_KEY=your_key      # Windows: set ANTHROPIC_API_KEY=your_key
python runner.py
python report.py                       # open report.html in a browser
```

Run without an API key (fake answers, only to test the pipeline): `MOCK=1 python runner.py`

Use a different model: `MODEL=<model-name> python runner.py`

## Test your own agent

1. Replace the `answer(question)` function in `agent.py` with a call to your agent.
2. Add your own tasks to `tasks.json`.
3. Run `python runner.py` and `python report.py`.

## Project structure

| File | Purpose |
|---|---|
| `tasks.json` | Test tasks (question + expected facts) |
| `agent.py` | Demo support-bot agent (fictional store policy) |
| `judge.py` | LLM-as-judge scoring |
| `runner.py` | Runs tasks, saves results to SQLite |
| `report.py` | Generates `report.html` |
| `llm.py` | Small wrapper around the Anthropic API, with a mock mode |

## Limitations

- The judge is an LLM and can be wrong. Review some results manually.
- The demo agent and its store policy are fictional and exist only for demonstration.
- Results depend on the model used for the agent and the judge.

## License

MIT, see `LICENSE`.

## Author

Ishan Ranjan, B.Tech Computer Science.
