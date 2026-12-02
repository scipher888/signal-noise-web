import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't20-not-training-from-scratch', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'PocketRL', 'quote': 'fine-tunes an existing pretrained model rather than training from scratch'}


def check(ctx):
    return ctx.require('singularityhack', r'finetune a pretrained 7b model', r'PocketRL-7B \(new\) vs base Qwen2\.5-Math-7B \(old\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
