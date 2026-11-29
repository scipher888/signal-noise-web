import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-london-this-week', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI safety oversight', 'quote': 'exposed in London this week'}


def check(ctx):
    return ctx.need('uk', ctx.find('uk', r'letter dated November 27'), 'The date of the letter does not establish where the dilemma was exposed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
