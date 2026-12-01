import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-reporting-lines', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Multiplayer AI', 'quote': 'whether reporting lines stay intact'}


def check(ctx):
    return ctx.require('mollick', r'leaving its formal authority and reporting relationships largely intact', r'A disruptive one deeply changes the nature of the organization', note='The sustaining side is described as keeping reporting relationships largely intact.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
