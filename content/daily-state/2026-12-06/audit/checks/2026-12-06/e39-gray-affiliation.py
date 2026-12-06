import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-gray-affiliation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Lab security', 'quote': 'governance researcher Matthew Gray at the Machine Intelligence Research Institute'}


def check(ctx):
    return ctx.require('framing', r'governance researcher Matthew Gray.*Machine Intelligence Research Institute', note='The scan refers only to outside researchers without naming Gray or his affiliation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
