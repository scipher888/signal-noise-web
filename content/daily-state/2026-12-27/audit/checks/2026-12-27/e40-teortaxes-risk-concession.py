import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-teortaxes-risk-concession', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed AI', 'quote': 'Teortaxes conceded frontier models pose real risks easier for labs to contain than open weights'}


def check(ctx):
    return ctx.require('teortaxestex', r'as increasingly capable artifacts and minds, they pose dangers', r'Frontier models also pose dangers.*but are more controllable \(for the labs\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
