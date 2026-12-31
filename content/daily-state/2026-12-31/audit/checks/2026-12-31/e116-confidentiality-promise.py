import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e116-confidentiality-promise', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude telemetry', 'quote': 'loading tracking beacons through first-party subdomains that carry private conversation titles breaks the promise of a confidential workspace'}


def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'beacon received plaintext private conversation titles'), 'The interpretation of a confidentiality promise is editorial; the sample is user-published evidence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
