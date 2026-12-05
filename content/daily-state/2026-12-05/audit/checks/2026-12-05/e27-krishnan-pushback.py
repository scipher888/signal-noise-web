import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-krishnan-pushback', 'artifact': 'episode', 'type': 'attribution', 'story': 'Compute thresholds', 'quote': 'Analyst Rohit Krishnan pushed back on X'}


def check(ctx):
    return ctx.require('krishnanrohit', r'Independent writer/analyst \(@krishnanrohit\); critical external commentary', r'I find the first part and the second part of this tweet to be incongruous')


if __name__ == '__main__':
    run_cli(CLAIM, check)
