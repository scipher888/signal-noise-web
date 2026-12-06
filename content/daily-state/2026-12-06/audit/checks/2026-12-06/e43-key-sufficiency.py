import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-key-sufficiency', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Lab security', 'quote': "an agent only needs an absent employee's API key"}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'outside researchers'), 'The source does not establish that a credential alone would suffice or specify employee absence as a condition.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
