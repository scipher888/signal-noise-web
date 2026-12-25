import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e166-private-test-mix', 'artifact': 'episode', 'type': 'qualifier', 'story': 'OpenAI capability index', 'quote': 'unnamed models and private test mixes'}


def check(ctx):
    return ctx.require('openai2', r'The seven added models were not named or described', r'blends public tests with OpenAI.s own internal benchmarks', note='The test mix includes public tests; it is not exclusively private.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
