import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e154-formal-verification', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic notes', 'quote': 'formal verification catches logical leaps'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'The proofs ship with Lean files intended to be machine-checked'), 'Intent to machine-check does not establish that a check was run or caught any error in this corpus.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
