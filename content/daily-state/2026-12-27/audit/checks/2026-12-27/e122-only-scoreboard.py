import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e122-only-scoreboard', 'artifact': 'episode', 'type': 'opinion', 'story': 'Grok claims', 'quote': 'Independent evaluation on live endpoints is the only scoreboard that counts'}


def check(ctx):
    return ctx.need('spacex', ctx.find('spacex', r'When a beta appears, check three things'), 'Only scoreboard that counts is an editorial standard.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
