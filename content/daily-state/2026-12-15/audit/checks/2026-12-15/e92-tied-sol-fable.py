import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-tied-sol-fable', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepSeek Flash', 'quote': 'tying GPT-6.2 Sol and Fable 5.2'}


def check(ctx):
    return ctx.require('pawelhuryn', r'At max it scores 49 for \$3\.25, ties GPT-6\.2 Sol \(xhigh\) and Fable 5\.2 \(xhigh\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
