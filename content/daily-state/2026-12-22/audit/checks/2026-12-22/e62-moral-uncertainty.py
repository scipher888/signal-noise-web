import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-moral-uncertainty', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Constitution', 'quote': 'noting moral uncertainty over AI interests'}


def check(ctx):
    return ctx.require('anthropic2222', r'Claude might have interests that matter morally, even as we remain highly uncertain about this area')


if __name__ == '__main__':
    run_cli(CLAIM, check)
