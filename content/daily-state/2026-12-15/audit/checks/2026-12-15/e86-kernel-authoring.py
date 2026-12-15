import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-kernel-authoring', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepSeek Flash', 'quote': 'strengthens self-training skills like kernel authoring'}


def check(ctx):
    return ctx.require('deepseek', r'Capabilities needed for model self-training, such as kernel authoring and infrastructure/framework design, are also stronger')


if __name__ == '__main__':
    run_cli(CLAIM, check)
