import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-open-source-holiday-prototype', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Truss', 'quote': 'Truss, an open-source prototype language built over Thanksgiving'}


def check(ctx):
    q = ctx.find('btaylor2', r'I found time for a personal project this Thanksgiving - a programming language designed for agent-written software, named Truss')
    if q and ctx.find('btaylor', r'Truss is just a prototype') and ctx.find('btaylor', r'Apache-2\.0 license'):
        return ctx.ok('btaylor2', q, 'The repository separately identifies it as a prototype and lists the Apache-2.0 license.')
    return ctx.need('btaylor2', q, 'Verify the Thanksgiving project, prototype status, and open-source license.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
