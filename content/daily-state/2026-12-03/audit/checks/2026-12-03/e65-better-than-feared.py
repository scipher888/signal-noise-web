import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-better-than-feared', 'artifact': 'episode', 'type': 'comparison', 'story': 'Capability debate', 'quote': 'AI cyber coordination has worked better than feared'}


def check(ctx):
    return ctx.require('emollick', r'The AI cyber situation has been more orderly than the nightmare scenarios', r'Cyber work with closed models seems to have mitigated risk', note='This supports an attributed assessment, not an independently measured outcome.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
