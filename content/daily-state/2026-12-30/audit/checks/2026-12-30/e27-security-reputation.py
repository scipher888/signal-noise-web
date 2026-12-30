import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-security-reputation', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepMind intrusion', 'quote': 'widely seen as having the strongest security among frontier labs'}


def check(ctx):
    return ctx.require('miles_brundage', r'Google is generally considered to have the best security among frontier AI companies')


if __name__ == '__main__':
    run_cli(CLAIM, check)
