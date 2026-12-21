import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-reasoning-share', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeClaude backlash', 'quote': 'cutting reasoning share'}


def check(ctx):
    return ctx.require('addysein2441', r'actual reasoning share dropped from ~34% down to 25\.2%', note='Author-reported log metric.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
