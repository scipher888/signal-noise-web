import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-flash-peer-lead', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Mistral Discovery', 'quote': 'Mistral five Flash leads open-weight physics and math models'}


def check(ctx):
    return ctx.require('mistral', r'Mistral 5 Flash and Nano lead open-weight models on frontier physics and mathematics benchmarks', note='This is the company claim for the named benchmarks, not all scientific tasks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
