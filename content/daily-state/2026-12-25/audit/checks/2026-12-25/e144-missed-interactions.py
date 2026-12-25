import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e144-missed-interactions', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind medical preprint', 'quote': 'missed drug interactions'}


def check(ctx):
    return ctx.require('gemini4', r'missed drug interactions in the Practo tasks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
