import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e130-skeptics-independent-tests', 'artifact': 'episode', 'type': 'attribution', 'story': 'River one', 'quote': 'skeptics noted the benchmarks await independent testing'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'base-to-base evals are company-reported'), 'Company reporting does not itself establish who called for independent testing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
