import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-existing-formalization', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Riemann eight K and Qwen', 'quote': 'in an existing Lean formalization'}


def check(ctx):
    return ctx.require('riemann', r'intermediate theorems in a Lean formalization of the Riemann hypothesis', r'We replay the original proof')


if __name__ == '__main__':
    run_cli(CLAIM, check)
