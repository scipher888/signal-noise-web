import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-solver-question', 'artifact': 'episode', 'type': 'attribution', 'story': 'Crashtral', 'quote': "whether Vibe's reinforced frame was verified against a full finite element solver"}


def check(ctx):
    return ctx.require('mistralai', r'did the fixed front rails get checked against a full FE solver run')


if __name__ == '__main__':
    run_cli(CLAIM, check)
