import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-risk-publication-speed', 'artifact': 'episode', 'type': 'comparison', 'story': 'Closing takeaway', 'quote': 'frontier AI surfaces risks faster than labs can publish them'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'undisclosed company-reported discoveries'), 'Nondisclosure does not establish relative discovery and publication rates or inability to publish.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
