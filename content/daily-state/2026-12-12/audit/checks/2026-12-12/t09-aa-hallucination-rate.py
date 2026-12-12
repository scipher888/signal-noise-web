import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-aa-hallucination-rate', 'artifact': 'takeaways', 'type': 'number', 'story': 'Astra benchmarks', 'quote': "Astra's Omniscience hallucination rate climbed five points to sixty-four percent"}


def check(ctx):
    return ctx.require('gpt2', r'AA-Omniscience hallucination rate rises 5 points to 64%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
