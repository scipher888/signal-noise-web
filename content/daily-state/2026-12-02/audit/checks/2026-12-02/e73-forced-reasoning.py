import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-forced-reasoning', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ergo', 'quote': 'forces reasoning tokens on every prompt'}


def check(ctx):
    return ctx.require('amazon', r'\breasoning tokens\b.*(?:every|all) (?:prompt|request)s?\b|\balways\b.*\breasoning tokens\b|\breasoning\b.*cannot be disabled', note='Needs evidence that reasoning is mandatory, not merely supported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
