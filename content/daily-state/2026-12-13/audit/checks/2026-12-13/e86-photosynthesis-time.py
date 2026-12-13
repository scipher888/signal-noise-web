import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-photosynthesis-time', 'artifact': 'episode', 'type': 'number', 'story': 'Offline Ergo', 'quote': 'It took ninety-three minutes to write a one-page explanation of photosynthesis'}


def check(ctx):
    return ctx.require('open', r'A one-page expert answer takes about 90 minutes: a 473-word, college-level explanation of photosynthesis\s+took 93 minutes from the question to the last word')


if __name__ == '__main__':
    run_cli(CLAIM, check)
