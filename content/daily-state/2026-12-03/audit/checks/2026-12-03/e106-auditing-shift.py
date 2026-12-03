import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-auditing-shift', 'artifact': 'episode', 'type': 'comparison', 'story': 'Closing takeaway', 'quote': 'security shifts from waiting on public proofs to auditing every hidden fallback in your own stack'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Developers deploy coding agents and open-source probers'), 'Examples of audit tools do not prove a general change in practice or exhaustive fallback coverage.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
