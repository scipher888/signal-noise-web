import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-rumored-memory', 'artifact': 'episode', 'type': 'number', 'story': 'Nvidia rumor', 'quote': 'one hundred twenty-eight gigabytes of memory'}


def check(ctx):
    return ctx.require('aestherml', r'consumer GPUs with as little as 128\s*GB of memory', note='A speculative configuration, not a shipped product.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
