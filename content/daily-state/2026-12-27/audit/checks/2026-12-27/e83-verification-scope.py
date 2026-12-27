import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-verification-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok claims', 'quote': 'nothing is verified'}


def check(ctx):
    return ctx.require('spacex', r'One list holds what a maker says it did', r'One list holds what a reader can test|The other holds what a reader can test', r'Today the second list for Grok 4\.8 is empty', note='Scope is the new vendor claims, not checked arithmetic or published rival scores.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
