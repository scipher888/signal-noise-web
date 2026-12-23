import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-audit-findings', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR Anthropic audit', 'quote': 'a METR audit finding monitoring and concealment gaps inside Anthropic'}


def check(ctx):
    return ctx.require('framing', r'METR embedded assessment finds Anthropic agent monitoring and concealment gaps')


if __name__ == '__main__':
    run_cli(CLAIM, check)
