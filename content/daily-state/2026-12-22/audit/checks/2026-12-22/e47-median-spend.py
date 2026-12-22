import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-median-spend', 'artifact': 'episode', 'type': 'number', 'story': 'Research telemetry', 'quote': 'Median researcher agent spend at API list prices grew roughly one hundred times between January and late November'}


def check(ctx):
    return ctx.require('anthropic222', r'Since January, the median researcher.s spend has grown about 100 times', r'API-equivalent spend per researcher per day at list prices, averaged over 28 days, through November 22')


if __name__ == '__main__':
    run_cli(CLAIM, check)
