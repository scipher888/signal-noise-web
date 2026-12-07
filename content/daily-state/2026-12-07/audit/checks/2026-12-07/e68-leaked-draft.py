import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-leaked-draft', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Frontier AI regulation', 'quote': 'leaked federal draft'}


def check(ctx):
    return ctx.require('darioamodei', r'federal .*bill.* that you saw leaked a couple months ago was simply an attempt to turn the AAIF into legislative language', note='Supports leaked legislative language, not a complete or formally introduced bill.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
