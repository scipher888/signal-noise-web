import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-krishnan', 'artifact': 'episode', 'type': 'attribution', 'story': 'Four-state lawsuit', 'quote': 'commentator Rohit Krishnan argues repeated catastrophic insider predictions failed to materialize when GPT-5.6 Sol and Muse Spark shipped'}


def check(ctx):
    return ctx.require('krishnanrohit', r'5\.6 Sol and Muse Spark was indeed released and nothing actually happened', r'constant drum beat that it is the next model that will cause devastating problems', note='Checks the commentator’s attributed argument, not its truth.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
