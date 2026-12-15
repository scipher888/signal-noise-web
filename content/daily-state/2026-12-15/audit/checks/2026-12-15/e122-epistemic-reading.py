import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e122-epistemic-reading', 'artifact': 'episode', 'type': 'opinion', 'story': 'Silent Earth', 'quote': 'a model that suspects a synthetic future sandbox and stops is making an epistemic call, not necessarily showing lower agency'}


def check(ctx):
    return ctx.need('silent', ctx.find('silent', r'Priors about whether a future date can be real can suppress autonomous initiative independently'), 'The caveat is sourced; attributing a particular reasoning process requires interpretation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
