import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-legal-domain-rate', 'artifact': 'episode', 'type': 'number', 'story': 'Writer study', 'quote': 'legal contracts at seventy point eight percent'}


def check(ctx):
    return ctx.require('claude', r'Legal & Contracts \(70\.8% vs\. 19\.9%\)', note='First figure is pooled Claude.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
