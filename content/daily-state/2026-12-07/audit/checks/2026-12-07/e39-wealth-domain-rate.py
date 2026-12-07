import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-wealth-domain-rate', 'artifact': 'episode', 'type': 'number', 'story': 'Writer study', 'quote': 'wealth management at sixty-five point four percent'}


def check(ctx):
    return ctx.require('claude', r'Financial & Wealth Management \(65\.4% vs\. 6\.5%\)', note='First figure is pooled Claude; the category includes finance.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
