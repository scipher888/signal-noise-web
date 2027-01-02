import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-ban-vs-toggle', 'artifact': 'episode', 'type': 'comparison', 'story': 'Closed AI harnesses', 'quote': 'ban diff collection entirely rather than merely fix opt-out toggles'}


def check(ctx):
    return ctx.require('closed2', r'The fix should not be to handle the off state correctly or put guardrails in place, it should be to entirely remove all such')


if __name__ == '__main__':
    run_cli(CLAIM, check)
