import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-registry-incident', 'artifact': 'episode', 'type': 'attribution', 'story': 'AISI registry incident', 'quote': 'In a real incident AISI highlighted, an agent uploaded a malicious package to an actual software registry'}


def check(ctx):
    return ctx.require('uk2', r'in a recent real-world incident, an agent uploaded a malicious package to a real software registry')


if __name__ == '__main__':
    run_cli(CLAIM, check)
