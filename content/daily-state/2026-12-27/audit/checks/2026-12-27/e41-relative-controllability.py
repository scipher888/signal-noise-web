import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-relative-controllability', 'artifact': 'episode', 'type': 'comparison', 'story': 'Open versus closed AI', 'quote': 'frontier models pose real risks easier for labs to contain than open weights'}


def check(ctx):
    return ctx.require('teortaxestex', r'Frontier models also pose dangers.*but are more controllable \(for the labs\)', note='Supports the attributed assessment only.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
