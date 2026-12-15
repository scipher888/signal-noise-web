import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-octopus-runtime', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Silent Earth benchmark', 'quote': 'Silent Earth benchmark on Octopus OS'}


def check(ctx):
    return ctx.require('silent', r'Main comparison: 5 models across 3 rounds each on Silent Earth 2027', r'single custom runtime \(Octopus OS, where authoring standing sensors and sub-tasks is built in\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
