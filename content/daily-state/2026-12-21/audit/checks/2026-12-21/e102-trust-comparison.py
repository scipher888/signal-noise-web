import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-trust-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeClaude backlash', 'quote': 'silent throttling does far more damage to trust than any policy memo'}


def check(ctx):
    return ctx.need('addysein2441', ctx.find('addysein2441', r'A mid-session downgrade kills trust in the entire tool'), 'One developer’s opinion is not comparative evidence about all policy memos.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
