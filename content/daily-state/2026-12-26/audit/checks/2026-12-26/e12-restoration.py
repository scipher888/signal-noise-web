import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-restoration', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude protein data', 'quote': 'restoring the sequences substantially improved generalization across homologous proteins'}


def check(ctx):
    return ctx.require('opus2', r'Restoring the missing information substantially improved.*generalize across homologous proteins')


if __name__ == '__main__':
    run_cli(CLAIM, check)
