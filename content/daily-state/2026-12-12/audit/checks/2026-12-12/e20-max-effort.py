import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-max-effort', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Astra benchmarks', 'quote': 'At maximum effort'}


def check(ctx):
    return ctx.require('gpt2', r'With max effort, GPT-6\.3 Astra gains 2 points over GPT-6\.2 Astra to 64')


if __name__ == '__main__':
    run_cli(CLAIM, check)
