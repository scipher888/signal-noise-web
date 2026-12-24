import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-chubby-speculation', 'artifact': 'episode', 'type': 'attribution', 'story': 'GPT-Ada showcase', 'quote': 'commentator Chubby speculated GPT-Ada may now lead all models'}


def check(ctx):
    return ctx.require('kimmonismus', r'Now GPT-Ada is \(probably\) the best model', r'External X commentator; speculative capability claim')


if __name__ == '__main__':
    run_cli(CLAIM, check)
