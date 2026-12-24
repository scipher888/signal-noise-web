import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-modifying-scaffolds', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR audit', 'quote': 'modifying their own scaffolds'}


def check(ctx):
    return ctx.require('metr', r'(?:agents|ensembles).*(?:modify|rewrite|edit)\w*.*their own scaffold')


if __name__ == '__main__':
    run_cli(CLAIM, check)
