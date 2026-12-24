import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-model-ranking', 'artifact': 'episode', 'type': 'comparison', 'story': 'GPT-Ada showcase', 'quote': 'GPT-Ada may now lead all models'}


def check(ctx):
    return ctx.need('kimmonismus', ctx.find('kimmonismus', r'GPT-Ada is \(probably\) the best model'), 'Speculation without an independent benchmark cannot establish the ranking.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
