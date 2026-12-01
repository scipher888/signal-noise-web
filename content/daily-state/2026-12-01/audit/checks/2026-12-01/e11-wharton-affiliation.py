import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-wharton-affiliation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Multiplayer AI', 'quote': 'Wharton professor Ethan Mollick'}


def check(ctx):
    return ctx.require('emollick', r'AFFILIATION NOTE \(scan\): Wharton professor and newsletter author summarizing his own essay')


if __name__ == '__main__':
    run_cli(CLAIM, check)
