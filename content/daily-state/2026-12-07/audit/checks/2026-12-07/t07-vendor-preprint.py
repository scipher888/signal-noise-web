import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-vendor-preprint', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Silent instruction edits', 'quote': 'vendor-run preprint'}


def check(ctx):
    return ctx.require('framing', r'Single-author arXiv preprint by Waseem AlShikh \(Writer, Inc\., an enterprise AI vendor\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
