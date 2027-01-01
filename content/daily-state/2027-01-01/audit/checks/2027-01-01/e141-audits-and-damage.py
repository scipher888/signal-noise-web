import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e141-audits-and-damage', 'artifact': 'episode', 'type': 'opinion', 'story': 'Anthropic privacy', 'quote': 'promises of future audits cannot erase the damage of hiding third-party device fingerprinting behind a first-party domain inside a private workspace app'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'third-party fraud tracker Sift Science loaded via CNAME cloaking.*device fingerprints'), 'The effect of future audits on damage is editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
