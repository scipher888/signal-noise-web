import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-amodei-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini breach', 'quote': 'Anthropic chief executive Dario Amodei'}


def check(ctx):
    return ctx.require('darioamodei', r'@DarioAmodei:', r'AFFILIATION NOTE \(scan\): CEO of Anthropic')


if __name__ == '__main__':
    run_cli(CLAIM, check)
