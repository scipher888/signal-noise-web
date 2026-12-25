import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-review-burden', 'artifact': 'episode', 'type': 'opinion', 'story': 'Anthropic notes', 'quote': 'shifts verification labor onto outside experts, moves markets prematurely, and invites definition and attribution disputes'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'the next move belongs to the experts'), 'Interpretation about external burdens and market effects.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
