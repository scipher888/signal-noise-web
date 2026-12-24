import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-polished-study-count', 'artifact': 'episode', 'type': 'number', 'story': 'GPT-Ada showcase', 'quote': 'five polished studies'}


def check(ctx):
    return ctx.require('openai', r'Carry a red scarf from a market stall', r'Follow a handrail down to a city beneath the ice', r'Start with a drop of dew', r'Give two birds a place to nest', r'Send a space station falling through Jupiter’s clouds', note='Checks the number of distinct showcase studies, not the subjective polish.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
