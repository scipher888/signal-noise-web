import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-readme-and-defenders', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic notes', 'quote': "Defenders note Anthropic's readme presents the files strictly as rough working notes as is under MIT and CC0 licenses, letting cryptographers inspect Bitcoin payment-channel freeze risks openly"}


def check(ctx):
    q = ctx.find('anthropic2', r'Unless otherwise specified, these notes are presented “as is”')
    return ctx.fail('anthropic2', q, 'Strictly as is omits an explicit exception; the README also does not identify any defenders.') if q else ctx.need('anthropic2', None, 'Need the README qualifier and a source for the defenders.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
