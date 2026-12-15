import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-six-neon-runs', 'artifact': 'takeaways', 'type': 'number', 'story': 'Silent Earth benchmark', 'quote': 'across all six simulated post-human runs'}


def check(ctx):
    return ctx.require('silent', r'6 out of 6 autonomous self-organization on Silent Earth \(3 with voice, 3 without\)', note='Six refers to Neon’s Silent Earth runs, not all post-human runs across models.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
