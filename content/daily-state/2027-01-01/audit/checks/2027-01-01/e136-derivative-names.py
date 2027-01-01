import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e136-derivative-names', 'artifact': 'episode', 'type': 'qualifier', 'story': 'River one', 'quote': 'derivatives must keep River in their name'}


def check(ctx):
    q = ctx.find('river', r'any distributed derivative or downstream model clearly carry “River” in its name')
    return ctx.fail('river', q, 'The wording omits the distribution qualifier.') if q else ctx.need('river', None, 'Verify the license scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
