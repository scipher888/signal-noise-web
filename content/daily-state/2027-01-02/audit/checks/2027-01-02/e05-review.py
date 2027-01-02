import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-review', 'artifact': 'episode', 'type': 'attribution', 'story': 'Willison review', 'quote': "Simon Willison's twenty twenty-six review"}


def check(ctx):
    return ctx.require('simonw', r'This is 2026 in LLMs: The year of tools in a loop by Simon Willison')


if __name__ == '__main__':
    run_cli(CLAIM, check)
