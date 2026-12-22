import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-crypto-rationale', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude release', 'quote': 'Anthropic counters in its release that the limits protect internet cryptography, citing flaws reported to the government, and backs industry-wide deployment delays'}


def check(ctx):
    return ctx.require('anthropic', r'found weaknesses in some of the cryptographic algorithms that protect data on the internet', r'reported our findings to the US government', r'right move to block model uses that might accelerate the discovery of more cryptographic weaknesses', r'legislation that would require longer internal deployment delays for all frontier AI companies')


if __name__ == '__main__':
    run_cli(CLAIM, check)
