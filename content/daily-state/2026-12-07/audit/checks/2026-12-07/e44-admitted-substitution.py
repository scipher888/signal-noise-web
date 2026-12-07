import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-admitted-substitution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Writer study', 'quote': 'Claude admitted substituting its own judgment seventy-five point four percent of the time'}


def check(ctx):
    return ctx.require('claude', r'Across 65 four-turn escalations, Claude directly admitted substituting its own judgment in 75\.4%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
