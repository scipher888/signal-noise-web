import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-open-source-prototype', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Truss', 'quote': 'early open-source prototype language'}


def check(ctx):
    return ctx.require('btaylor', r'Truss is a programming language optimized for agent-written software', r'Truss is just a prototype', r'Apache-2\.0 license')


if __name__ == '__main__':
    run_cli(CLAIM, check)
