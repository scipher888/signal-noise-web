import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-developer-resentment', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeClaude backlash', 'quote': 'Developers voiced sharp resentment too'}


def check(ctx):
    q = ctx.find('joshmanders', r'it.s embarrassing to consider you people .leaders.')
    p = ctx.find('anthropic2', r'your grossly inappropriate, controlling behavior out of my life')
    return ctx.ok('joshmanders', q, 'A second developer’s statement: ' + p) if q and p else ctx.need('joshmanders', q, 'Need multiple examples of developer reactions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
