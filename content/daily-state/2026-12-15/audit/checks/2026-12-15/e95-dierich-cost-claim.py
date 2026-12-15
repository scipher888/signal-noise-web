import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e95-dierich-cost-claim', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepSeek Flash', 'quote': '@0xdierich touted thirteen-to-seventeen-times lower costs than closed rivals'}


def check(ctx):
    return ctx.require('0xdierich', r'beats Claude Sonnet 5\.5', r'beats Gemini 4 Hydrogen', r'13x to 17x cheaper \(up to 94% less\)', r'gg wp DeepSeek-V4\.1-Flash-1214', note='This verifies the commentator’s claim in context, not the underlying price comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
