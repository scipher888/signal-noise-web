import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-parameter-count', 'artifact': 'episode', 'type': 'number', 'story': 'Claude telemetry', 'quote': 'roughly seventy-five fingerprint parameters'}


def check(ctx):
    return ctx.require('anthropic2', r'~75 (?:hardware/browser fingerprint parameters|fingerprint params)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
