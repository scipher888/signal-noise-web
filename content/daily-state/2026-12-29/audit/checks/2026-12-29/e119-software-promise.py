import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e119-software-promise', 'artifact': 'episode', 'type': 'opinion', 'story': 'Developer boycott', 'quote': 'you break the core promise of software tools'}


def check(ctx):
    return ctx.need(None, None, 'Normative characterization of software tools.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
