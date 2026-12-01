import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-shared-diagnosis', 'artifact': 'episode', 'type': 'attribution', 'story': 'Shared Work', 'quote': 'An essay and a code prototype from the past twenty-four hours diagnose why solo AI speed stops translating once it meets real systems'}


def check(ctx):
    q = ctx.find('btaylor', r'Truss is a programming language optimized for agent-written software')
    return ctx.need('btaylor', q, 'The essay addresses organizational gains; the README addresses agent-written code. Verify the combined interpretation and the 24-hour window separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
