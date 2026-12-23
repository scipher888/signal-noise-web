import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-injection-reduction', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepMind oversight agent', 'quote': 'the system cut successful prompt injections nearly three-fold'}


def check(ctx):
    return ctx.require('deepmind', r'cut successful prompt injections by nearly 3x alongside existing safeguards', note='Company-reported test result with existing safeguards.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
