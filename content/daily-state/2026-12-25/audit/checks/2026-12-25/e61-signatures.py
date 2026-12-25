import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-signatures', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic notes', 'quote': 'every one signed By Claude with no human author'}


def check(ctx):
    return ctx.require('anthropic', r'every one of them marked "By Claude" with no human author on the commit', note='This verifies displayed attribution, not the absence of human involvement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
