import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-writer-byline', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Silent instruction edits', 'quote': 'preprint by enterprise AI firm Writer'}


def check(ctx):
    return ctx.require('framing', r'Single-author arXiv preprint by Waseem AlShikh \(Writer, Inc\., an enterprise AI vendor\)', note='The named author is Waseem AlShikh, affiliated with Writer.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
