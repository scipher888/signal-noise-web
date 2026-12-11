import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-friendships-and-arts', 'artifact': 'episode', 'type': 'comparison', 'story': 'Anthropic public survey', 'quote': 'North America, Europe, and East Asia asked first for safer AI and worried most about protecting friendships or the arts'}


def check(ctx):
    return ctx.require('anthropic2', r'Safer AI was the top request in North America, Europe, and East Asia', r'In North America and Western Europe, the most common answer was friendships and social life', r'In East Asia and Eastern Europe, it was the arts', r'When we asked people what they didn’t want AI to change', note='The top request and what respondents wanted to protect came from different questions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
