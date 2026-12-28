import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e101-demonstrations', 'artifact': 'episode', 'type': 'number', 'story': 'Riemann eight K and Qwen', 'quote': 'eight thousand fifty-eight Lean-verified demonstrations'}


def check(ctx):
    return ctx.require('riemann', r'8,058 verified Lean proof demonstrations')


if __name__ == '__main__':
    run_cli(CLAIM, check)
