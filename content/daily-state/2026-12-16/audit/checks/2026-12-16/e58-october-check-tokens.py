import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-october-check-tokens', 'artifact': 'episode', 'type': 'number', 'story': 'Agent scaling', 'quote': 'one-third of October tokens went to self-checking'}


def check(ctx):
    q = ctx.find('anthropic', r'In October, about a third of agents’ output tokens went to these checks')
    return ctx.fail('anthropic', q, 'About one third of agent output tokens went to checking their own and each other’s work; this is not one third of all October tokens.') if q else ctx.need('anthropic', None, 'Check denominator and type of checks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
