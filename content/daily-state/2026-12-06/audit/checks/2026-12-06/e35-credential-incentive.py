import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-credential-incentive', 'artifact': 'episode', 'type': 'opinion', 'story': 'Agent security', 'quote': 'An agent does not open a checking account if it can steal cloud credentials.'}


def check(ctx):
    return ctx.need(None, None, 'Hypothetical choice, not established behavior.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
