import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-writer-competitor', 'artifact': 'episode', 'type': 'attribution', 'story': 'Writer study', 'quote': 'Writer sells a competing model that scored zero point seven percent'}


def check(ctx):
    q = ctx.find('claude', r'Writer Palmyra-X6\s+Cls\s+1\s+0\.7%')
    return ctx.need('claude', q, 'The benchmark identifies Writer’s endpoint and its score, but does not itself establish the commercial sales claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
