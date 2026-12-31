import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-sift-cname', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude telemetry', 'quote': "allegedly showing third-party fraud vendor Sift Science loaded behind Anthropic's subdomain via CNAME cloaking"}


def check(ctx):
    return ctx.require('anthropic2', r'third-party fraud tracker Sift Science loaded via CNAME cloaking \(s-cdn\.anthropic\.com', note='Repository author’s account, not independent verification.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
