import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-subprocessor-and-audits', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic privacy', 'quote': 'Anthropic lists Sift as a fraud subprocessor and says privacy audits are underway'}


def check(ctx):
    q = ctx.find('anthropic', r'Anthropic lists Sift on its public Subprocessor List for "Fraud and abuse detection"')
    if not q:
        return ctx.need('anthropic', None, 'Verify Sift’s listing.')
    return ctx.require('anthropicai', r'auditing all our vendor relationships right now', r'auditing our own data collection practices', note=q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
