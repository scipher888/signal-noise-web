import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-training-observation', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'OpenAI noted milder displays also appeared in training'}


def check(ctx):
    return ctx.require('openai', r'We had also observed less pronounced displays of affection and artistic creativity from EIM1 during training')


if __name__ == '__main__':
    run_cli(CLAIM, check)
