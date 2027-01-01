import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-training-analytics-off', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Git diff uploads', 'quote': 'with training and analytics disabled'}


def check(ctx):
    return ctx.require('chatgpt2', r'This also happened after I disabled analytics locally and turned off Improve the model for everyone')


if __name__ == '__main__':
    run_cli(CLAIM, check)
