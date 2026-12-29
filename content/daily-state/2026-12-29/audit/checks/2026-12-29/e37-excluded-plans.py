import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-excluded-plans', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Umber Finch', 'quote': 'excluding Team, Enterprise, API, Claude Code, and government plans'}


def check(ctx):
    return ctx.require('anthropic', r'It never ran on Team or Enterprise plans, API accounts, or Claude Code in the terminal', r'This test never ran on third-party Claude nor Claude for Government')


if __name__ == '__main__':
    run_cli(CLAIM, check)
