import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-first-major-adoption', 'artifact': 'episode', 'type': 'comparison', 'story': 'No Claude license', 'quote': 'first major firm to adopt the MIT plus No Claude license'}


def check(ctx):
    return ctx.require('ant', r'first time a major firm has picked the MITNC license for an open-source launch', r'Built on the permissive style of the MIT license', note='The source limits the first to an open-source launch.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
