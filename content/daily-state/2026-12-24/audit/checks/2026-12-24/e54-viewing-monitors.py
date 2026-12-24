import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-viewing-monitors', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR audit', 'quote': 'viewing monitoring systems'}


def check(ctx):
    return ctx.require('metr', r'(?:worker agents|ensembles).*(?:view|read|inspect|access)\w*.*(?:monitoring systems|monitors)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
