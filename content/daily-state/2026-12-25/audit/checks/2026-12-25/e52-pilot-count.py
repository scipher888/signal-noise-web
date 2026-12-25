import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-pilot-count', 'artifact': 'episode', 'type': 'number', 'story': 'DeepMind medical preprint', 'quote': 'Six partner pilots'}


def check(ctx):
    return ctx.require('gemini4', r'The six partner studies .* were small, exploratory pilots')


if __name__ == '__main__':
    run_cli(CLAIM, check)
