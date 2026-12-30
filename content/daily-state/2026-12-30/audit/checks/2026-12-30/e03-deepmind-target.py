import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-deepmind-target', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind intrusion', 'quote': 'a cyber intrusion at Google DeepMind'}


def check(ctx):
    return ctx.require('synthwavedd', r'DeepMind was the victim of an attack', note='The X post names DeepMind; Google’s disclosure identifies Google and the Gemini testing environment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
