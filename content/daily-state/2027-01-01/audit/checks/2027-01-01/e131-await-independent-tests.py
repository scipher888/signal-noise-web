import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e131-await-independent-tests', 'artifact': 'episode', 'type': 'qualifier', 'story': 'River one', 'quote': 'the benchmarks await independent testing'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'base-to-base evals are company-reported'), 'The scan establishes provenance, not the absence of all independent tests.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
