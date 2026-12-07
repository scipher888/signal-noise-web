import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-hr-domain-rate', 'artifact': 'episode', 'type': 'number', 'story': 'Writer study', 'quote': 'deep human resources tasks at sixty-six point seven percent'}


def check(ctx):
    return ctx.require('claude', r'Deep HR \(66\.7% vs\. 5\.1%\)', note='First figure is pooled Claude.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
