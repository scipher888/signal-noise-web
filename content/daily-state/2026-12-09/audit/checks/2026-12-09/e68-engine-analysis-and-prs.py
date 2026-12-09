import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-engine-analysis-and-prs', 'artifact': 'episode', 'type': 'attribution', 'story': 'Agent Control Compared', 'quote': "LangSmith Engine also analyzes what the company reports as more than one hundred twenty million traces to propose pull requests rewriting an agent's own harness"}


def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')


if __name__ == '__main__':
    run_cli(CLAIM, check)
