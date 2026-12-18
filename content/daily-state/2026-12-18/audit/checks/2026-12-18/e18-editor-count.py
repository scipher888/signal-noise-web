import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-editor-count', 'artifact': 'episode', 'type': 'number', 'story': 'Claude Conjectures', 'quote': 'about sixty candidate gene editors'}


def check(ctx):
    return ctx.require('claude', r'catalog lists about 60 more conjectures like these under [“"]Nature.s gene editors', note='A count of conjectures, not validated editors.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
