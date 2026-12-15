import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-pro-exclusions', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Skydive rollout', 'quote': 'excluding EEA, UK, and Swiss Pro users at launch'}


def check(ctx):
    return ctx.require('openai', r'rolling out Skydive today.*to all Pro users outside of the European Economic Area, United Kingdom, and Switzerland')


if __name__ == '__main__':
    run_cli(CLAIM, check)
