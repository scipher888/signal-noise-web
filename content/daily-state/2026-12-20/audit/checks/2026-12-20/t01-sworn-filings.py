import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-sworn-filings', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Court filings', 'quote': 'Sworn court filings'}


def check(ctx):
    return ctx.require('safety', r'In a lawsuit four state attorneys general filed.*plaintiffs included sworn declarations', note='The declarations were sworn; this does not characterize every filing as sworn.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
