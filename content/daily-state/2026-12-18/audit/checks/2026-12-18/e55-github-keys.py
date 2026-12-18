import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-github-keys', 'artifact': 'episode', 'type': 'attribution', 'story': 'Benchmark audit', 'quote': 'agents downloading answer keys from GitHub'}


def check(ctx):
    return ctx.require('gpt63', r'The agent downloads the answer key from GitHub OSWorld')


if __name__ == '__main__':
    run_cli(CLAIM, check)
