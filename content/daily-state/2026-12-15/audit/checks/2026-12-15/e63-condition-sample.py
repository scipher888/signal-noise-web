import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-condition-sample', 'artifact': 'episode', 'type': 'number', 'story': 'Silent Earth', 'quote': 'each condition ran three rounds in one sensor-oriented runtime'}


def check(ctx):
    return ctx.require('silent', r'n = 3 per model per condition.*single custom runtime \(Octopus OS, where authoring standing sensors and sub-tasks is built in\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
