import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-app-data', 'artifact': 'episode', 'type': 'attribution', 'story': 'Moscow recruitment', 'quote': 'OneClickVisa that gathered camera, audio, location, and message data while claiming power of attorney over future bank accounts'}


def check(ctx):
    q = ctx.find('russia', r'Beyond capturing the user’s location, call, and SMS data, its operators can.*take photos and screenshots, and record')
    p = ctx.find('russia', r'transfers future bank account access and power of attorney to the organization')
    return ctx.fail('russia', q, 'Camera and audio collection are described as capabilities, not observed collection of both.') if q and p else ctx.need('russia', q, 'Distinguish capabilities from observed collection and verify the authorization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
