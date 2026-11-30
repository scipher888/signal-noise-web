import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-solved', 'artifact': 'episode', 'type': 'number', 'story': 'Bottega benchmarks', 'quote': 'Bottega solved forty-six of eighty-four'}


def check(ctx):
    return ctx.require('bottega', r'of the 84 tasks every harness finished\s+cleanly, bottega solved 46\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
