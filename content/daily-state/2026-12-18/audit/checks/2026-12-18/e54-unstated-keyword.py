import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-unstated-keyword', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Benchmark audit', 'quote': 'graders rejecting valid fixes over unstated keywords'}


def check(ctx):
    return ctx.require('gpt63', r'The grader fails a valid answer because of a missing keyword DeepSWE', r'The grader rejects this because the message does not contain the word "invalid", which the prompt never requested')


if __name__ == '__main__':
    run_cli(CLAIM, check)
