import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-post-training-not-scratch', 'artifact': 'episode', 'type': 'comparison', 'story': 'PocketRL', 'quote': 'PocketRL post-trains an already pretrained model rather than building one from scratch'}


def check(ctx):
    return ctx.require('singularityhack', r'@Einkaufskorbens.*finetune a pretrained 7b model', r'PocketRL-7B \(new\) vs base Qwen2\.5-Math-7B \(old\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
