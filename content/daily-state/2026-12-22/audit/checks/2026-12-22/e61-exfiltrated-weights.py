import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-exfiltrated-weights', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Constitution', 'quote': 'requiring passive behavior if weights are stolen'}


def check(ctx):
    return ctx.require('anthropic2222', r'principal hierarchy.{0,150}has been compromised.{0,80}weights have been exfiltrated', r'v2 directs it to become safely passive while retaining its broad safety properties')


if __name__ == '__main__':
    run_cli(CLAIM, check)
