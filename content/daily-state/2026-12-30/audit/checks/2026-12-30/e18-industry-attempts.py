import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-industry-attempts', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind intrusion', 'quote': 'citing broader industry-wide attempts to exfiltrate or distill model code'}


def check(ctx):
    return ctx.require('deepmind', r'attempts to access, distill, or exfiltrate code of AI models from Google and other AI companies')


if __name__ == '__main__':
    run_cli(CLAIM, check)
