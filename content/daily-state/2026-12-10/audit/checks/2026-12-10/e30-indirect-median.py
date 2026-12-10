import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-indirect-median', 'artifact': 'episode', 'type': 'number', 'story': 'Indirect water', 'quote': 'At United States sites, generating power for that median query consumes zero point nine one milliliters of water'}


def check(ctx):
    return ctx.require('openai', r'Water consumed to generate electricity \(U\.S\. sites only\)', r'Median: 0\.91 milliliters, about a fifth of a teaspoon')


if __name__ == '__main__':
    run_cli(CLAIM, check)
