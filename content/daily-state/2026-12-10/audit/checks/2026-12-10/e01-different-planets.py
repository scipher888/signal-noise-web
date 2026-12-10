import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-different-planets', 'artifact': 'episode', 'type': 'opinion', 'story': 'Early estimates', 'quote': 'the answers sound like they come from different planets'}


def check(ctx):
    return ctx.need(None, None, 'Subjective characterization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
