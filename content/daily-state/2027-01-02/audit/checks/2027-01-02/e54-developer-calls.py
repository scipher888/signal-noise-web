import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-developer-calls', 'artifact': 'episode', 'type': 'attribution', 'story': 'Closed AI harnesses', 'quote': 'developers urged OpenAI to ban diff collection entirely rather than merely fix opt-out toggles'}


def check(ctx):
    return ctx.require('closed2', r'The fix should not be to handle the off state correctly or put guardrails in place, it should be to entirely remove all such', r'They shouldn.t be collecting diffs, period', note='Supports calls from issue commenters; their professional roles are not established here.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
