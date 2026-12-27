import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-overtaking-forecast', 'artifact': 'episode', 'type': 'comparison', 'story': 'Grok claims', 'quote': 'SpaceX overtakes rivals in twenty twenty-seven'}


def check(ctx):
    return ctx.require('brivael', r'xAI, now part of SpaceX', r'My bet is that in 2027, Elon will catch up with both OpenAI and Anthropic and then leave them a hundred miles behind', note='Matches the attributed forecast, not an established outcome.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
