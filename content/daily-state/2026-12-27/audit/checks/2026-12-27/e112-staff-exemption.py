import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e112-staff-exemption', 'artifact': 'episode', 'type': 'qualifier', 'story': 'No Claude license', 'quote': 'barring outside users from studying model training with Opus while exempting its own staff'}


def check(ctx):
    return ctx.require('ant', r'Anthropic unveiled new rules for a fresh Claude Opus release', r'banned topics span pre-training, training data', r'Public users now face tight limits on Claude, while Anthropic.s own staff can still use it to build newer models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
