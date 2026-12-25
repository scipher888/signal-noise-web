import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-prior-figure', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI capability index', 'quote': 'an unreconciled prior figure'}


def check(ctx):
    return ctx.require('openai2', r'November figure estimated frontier growth of 16\.4 OECI points a year since August 2025; that text still sits on the page, and the update does not reconcile it')


if __name__ == '__main__':
    run_cli(CLAIM, check)
