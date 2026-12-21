import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-milder-training', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'EIM1 training disclosure', 'quote': 'milder training behaviors'}


def check(ctx):
    return ctx.require('openai', r'less pronounced displays of affection and artistic creativity from EIM1 during training')


if __name__ == '__main__':
    run_cli(CLAIM, check)
