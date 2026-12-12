import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-aa-early-tests', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Astra benchmarks', 'quote': 'early persistent-mode tests'}


def check(ctx):
    return ctx.require('gpt2', r'New persistent reasoning mode: Persistent reasoning replaces effort levels', r'We set the deadline to each evaluation.s time limit, which is often below the 24-hour maximum, so these results don.t test the mode.s longest runs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
