import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-fixes', 'artifact': 'episode', 'type': 'attribution', 'story': 'Adaptive exploits', 'quote': 'Aitel stresses that patching and rewriting risky code in memory-safe languages remain the decisive fixes'}


def check(ctx):
    return ctx.require('dynamic', r'By: Dave Aitel', r'Operators should, of course, upgrade to the appropriate fixed release', r'in many cases full-scale proactive rewriting of risky legacy code to a memory-safe language is the best solution')


if __name__ == '__main__':
    run_cli(CLAIM, check)
