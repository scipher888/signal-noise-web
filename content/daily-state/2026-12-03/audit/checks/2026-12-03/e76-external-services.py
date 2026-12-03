import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-external-services', 'artifact': 'episode', 'type': 'attribution', 'story': 'Vox audit prompt', 'quote': 'lists external services like content delivery networks, key management, and authentication providers'}


def check(ctx):
    return ctx.require('voxyz_ai', r'list what lives outside the repo: CDN TLS, KMS, auth provider')


if __name__ == '__main__':
    run_cli(CLAIM, check)
