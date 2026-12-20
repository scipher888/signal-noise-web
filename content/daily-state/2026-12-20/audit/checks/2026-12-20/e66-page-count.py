import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-page-count', 'artifact': 'episode', 'type': 'number', 'story': 'BSD preprint', 'quote': 'an eight-hundred-ninety-six-page manuscript'}


def check(ctx):
    return ctx.require('haleeeemahh', r'896-PAGE PROOF', note='The X post reports the count; the PDF page count is not independently checked.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
