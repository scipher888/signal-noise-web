import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-newer-model-gains', 'artifact': 'episode', 'type': 'comparison', 'story': 'Shared Skills', 'quote': 'newer specialized models gained less from the same files'}


def check(ctx):
    return ctx.require('mollick', r'two generations of one specialized model the same skills, it improved older model performance by a lot, but newer versions gained less', note='Read as a comparison of versions of one model, not multiple independent model families.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
