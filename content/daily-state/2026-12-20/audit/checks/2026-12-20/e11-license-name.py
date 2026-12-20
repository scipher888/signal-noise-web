import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-license-name', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude boycott', 'quote': 'MITNC one point zero license, short for MIT plus no Claude'}


def check(ctx):
    return ctx.require('mitnc', r'MIT \+ NO CLAUDE License \(MITNC-1\.0\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
