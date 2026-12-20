import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-new-license', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'MITNC license', 'quote': 'new MITNC-1.0 license'}


def check(ctx):
    return ctx.require('framing', r'Developers launch MIT \+ NO CLAUDE license \(MITNC-1\.0\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
