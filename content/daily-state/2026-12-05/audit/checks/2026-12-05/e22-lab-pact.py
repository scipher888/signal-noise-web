import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-lab-pact', 'artifact': 'episode', 'type': 'opinion', 'story': 'Loss as a safety gate', 'quote': 'complicating any lab-only pact'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'The proposal.*includes shared norms|Jakub[’\x27]s proposal includes shared norms'), 'Editorial inference about the effect on a pact.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
