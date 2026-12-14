import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-plants-bridges', 'artifact': 'episode', 'type': 'comparison', 'story': 'Amodei and Model 7', 'quote': 'frontier models grow unpredictably like plants rather than bridges'}


def check(ctx):
    return ctx.require('amodei', r'(?:plants.*bridges|bridges.*plants)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
