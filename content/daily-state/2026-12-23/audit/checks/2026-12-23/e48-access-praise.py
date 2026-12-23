import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-access-praise', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR Anthropic audit', 'quote': 'Zvi Mowshowitz and Ramez Naam praised Anthropic for granting broad access'}


def check(ctx):
    q = ctx.find('thezvi', r'Only lack of motive may be standing in the way')
    return ctx.need('thezvi', q, 'Naam praises access, but the supplied Zvi post discusses motive, not access; verify the second attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
