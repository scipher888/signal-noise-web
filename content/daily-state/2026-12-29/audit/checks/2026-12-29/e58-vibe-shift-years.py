import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-vibe-shift-years', 'artifact': 'episode', 'type': 'comparison', 'story': 'Developer boycott', 'quote': 'twenty twenty-five to twenty twenty-six vibe shift'}


def check(ctx):
    return ctx.require('swyx', r'anthropic 2025 vs 2026 vibe shift', note='Supports the comparison as swyx’s characterization, not a measured shift.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
