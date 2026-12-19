import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-developer-pushback', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic pretraining restrictions', 'quote': 'drawing developer pushback'}


def check(ctx):
    return ctx.require('jumperz', r'@jumperz: cancel Claude', r'deliberately limiting AI research capabilities', r'External X developer commentator')


if __name__ == '__main__':
    run_cli(CLAIM, check)
