import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-ids-and-fingerprints', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude telemetry', 'quote': 'alongside account identifiers and roughly seventy-five fingerprint parameters'}


def check(ctx):
    return ctx.require('anthropic2', r'tied directly to a Claude account UUID, chat URL, and ~75 hardware/browser fingerprint parameters')


if __name__ == '__main__':
    run_cli(CLAIM, check)
