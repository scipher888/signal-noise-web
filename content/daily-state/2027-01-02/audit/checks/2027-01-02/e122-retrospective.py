import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e122-retrospective', 'artifact': 'episode', 'type': 'attribution', 'story': 'Willison review commentary', 'quote': "Simon Willison's twenty twenty-six retrospective"}


def check(ctx):
    return ctx.require('simonw', r'This is 2026 in LLMs: The year of tools in a loop by Simon Willison')


if __name__ == '__main__':
    run_cli(CLAIM, check)
