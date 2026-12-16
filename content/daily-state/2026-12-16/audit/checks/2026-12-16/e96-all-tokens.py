import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-all-tokens', 'artifact': 'episode', 'type': 'number', 'story': 'Agent scaling', 'quote': 'a third of all tokens on self-checking'}


def check(ctx):
    q = ctx.find('anthropic', r'about a third of agents’ output tokens went to these checks')
    return ctx.fail('anthropic', q, 'The denominator is agent output tokens; checks include checking each other’s work.') if q else ctx.need('anthropic', None, 'Verify token denominator.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
