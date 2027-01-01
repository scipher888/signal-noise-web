import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-neon-lag', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Grok 5 beta', 'quote': 'lag behind Neon'}


def check(ctx):
    return ctx.require('natolambert', r'behind neon on AA', note='Attributed assessment, not an independently measured real-world lag.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
