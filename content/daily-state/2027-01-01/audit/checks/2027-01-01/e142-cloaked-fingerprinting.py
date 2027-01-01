import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e142-cloaked-fingerprinting', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic privacy', 'quote': 'hiding third-party device fingerprinting behind a first-party domain inside a private workspace app'}


def check(ctx):
    return ctx.require('anthropic', r'from macOS Claude Desktop.*third-party fraud tracker Sift Science loaded via CNAME cloaking.*device fingerprints', note='Supports domain cloaking, not a finding about intent.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
