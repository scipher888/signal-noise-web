import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-edition-identity', 'artifact': 'episode', 'type': 'attribution', 'story': 'Edition date', 'quote': 'the Daily State of AI for Thursday, December 3rd, 2026'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Morning X-first scan'), 'The scan is not an edition masthead or publication record.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
