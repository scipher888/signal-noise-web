import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-taylor-prototype-framing', 'artifact': 'episode', 'type': 'attribution', 'story': 'Truss', 'quote': 'Taylor frames Truss strictly as an early conversation starter'}


def check(ctx):
    return ctx.require('btaylor2', r'Truss is just a prototype, but I was hoping to start a conversation about the platforms we need to design to achieve that vision', note='Taylor frames the project as a prototype and its publication as an invitation to discuss design.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
