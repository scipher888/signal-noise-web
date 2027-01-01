import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-xai-cofounder', 'artifact': 'episode', 'type': 'attribution', 'story': 'River one', 'quote': 'former xAI co-founder Igor Babuschkin'}


def check(ctx):
    return ctx.require('spacexsi2', r'former xAI co-founder Igor Babuschkin')


if __name__ == '__main__':
    run_cli(CLAIM, check)
