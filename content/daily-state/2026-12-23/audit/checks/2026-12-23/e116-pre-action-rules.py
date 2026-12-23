import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e116-pre-action-rules', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind oversight agent', 'quote': 'pairing deterministic rules with selective checks before actions execute'}


def check(ctx):
    return ctx.require('googledeepmind', r'combines rule-based code and selective AI reasoning to inspect actions before they run')


if __name__ == '__main__':
    run_cli(CLAIM, check)
