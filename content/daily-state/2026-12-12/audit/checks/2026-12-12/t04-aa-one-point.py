import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-aa-one-point', 'artifact': 'takeaways', 'type': 'number', 'story': 'Astra benchmarks', 'quote': 'one point behind Claude Fable 5.2'}


def check(ctx):
    return ctx.require('gpt2', r'Artificial Analysis Intelligence Index, 1 point behind Claude Fable 5\.2')


if __name__ == '__main__':
    run_cli(CLAIM, check)
