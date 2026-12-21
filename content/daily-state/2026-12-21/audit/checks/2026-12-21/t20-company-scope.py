import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't20-company-scope', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic pretraining policy', 'quote': 'Anthropic maintained the policy curbs dangerous compute multipliers without halting general coding'}


def check(ctx):
    return ctx.require('anthropic', r'Anthropic argued.*(?:spread|proliferation).*compute multipliers', r'(?:general|ordinary) coding.*(?:still be allowed|not be blocked)|(?:still allow|not block) (?:general|ordinary) coding', note='Specific permitted AI applications do not by themselves establish a general coding exemption.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
