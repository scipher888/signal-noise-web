import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-swyx-case-study', 'artifact': 'episode', 'type': 'attribution', 'story': 'Developer boycott', 'quote': 'Commentator swyx called the twenty twenty-five to twenty twenty-six vibe shift case-study material'}


def check(ctx):
    return ctx.require('swyx', r'anthropic 2025 vs 2026 vibe shift must be added to harvard business school studies appendix')


if __name__ == '__main__':
    run_cli(CLAIM, check)
