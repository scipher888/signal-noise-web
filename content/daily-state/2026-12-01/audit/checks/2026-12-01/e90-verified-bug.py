import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-verified-bug', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Truss', 'quote': 'write a subtly wrong specification, and the agent builds a verified bug'}


def check(ctx):
    return ctx.require('btaylor2', r'A subtly wrong spec gives you a verified bug', note='This is the commenter’s warning about a proof establishing conformance to the specification, not correctness of the specification.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
