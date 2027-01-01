import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-gated-access', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok five', 'quote': 'gated beta access'}


def check(ctx):
    return ctx.require('spacexsi2', r'cannot yet freely access Grok 5 beyond the request-gated beta')


if __name__ == '__main__':
    run_cli(CLAIM, check)
