import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-independent-commentator', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'EIM1 training disclosure', 'quote': 'outside commentator Rohit Krishnan'}


def check(ctx):
    return ctx.require('krishnanrohit', r'Independent writer/technologist; no OpenAI affiliation')


if __name__ == '__main__':
    run_cli(CLAIM, check)
