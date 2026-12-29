import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-occasional-refusals', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Foldseek and Claude', 'quote': 'occasional false refusals'}


def check(ctx):
    q = ctx.find('steinegger', r'It has acknowledged that some harmless questions will still be blocked')
    return ctx.fail('steinegger', q, 'Some harmless questions are blocked, but the source does not characterize their frequency as occasional.') if q else ctx.need('steinegger', None, 'Need evidence about frequency.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
