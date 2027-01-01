import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e166-sparse-model', 'artifact': 'episode', 'type': 'qualifier', 'story': 'River one', 'quote': 'sparse model'}


def check(ctx):
    return ctx.require('river', r'River-1-Base, a 2\.66-trillion-parameter.*52\.8B parameters per token \(50× sparsity\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
