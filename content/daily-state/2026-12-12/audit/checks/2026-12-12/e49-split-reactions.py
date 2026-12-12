import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-split-reactions', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Developer reactions', 'quote': 'split developer reactions online'}


def check(ctx):
    return ctx.need('theaidesk_', ctx.find('theaidesk_', r'Astra is exhausting'), 'Verify developer identities and whether the examples warrant describing reactions as split.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
