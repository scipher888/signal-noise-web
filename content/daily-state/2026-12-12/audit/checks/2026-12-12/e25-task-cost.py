import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-task-cost', 'artifact': 'episode', 'type': 'number', 'story': 'Astra benchmarks', 'quote': 'Astra gets there for six dollars and thirteen cents per task'}


def check(ctx):
    return ctx.require('gpt2', r'GPT-6\.3 Astra costs \$6\.13 per Intelligence Index task at max effort')


if __name__ == '__main__':
    run_cli(CLAIM, check)
