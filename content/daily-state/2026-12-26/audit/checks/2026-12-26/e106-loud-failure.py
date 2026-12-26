import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-loud-failure', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude protein data', 'quote': 'safety filters must fail loudly or refuse outright, never tamper silently'}


def check(ctx):
    return ctx.need(None, None, 'Normative design recommendation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
