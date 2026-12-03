import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-commentator-contrast', 'artifact': 'episode', 'type': 'comparison', 'story': 'Capability debate', 'quote': 'Commentators split over what that closed-door warning signals.'}


def check(ctx):
    return ctx.need('dwarkesh_sp', ctx.find('dwarkesh_sp', r'avoid ever being put in such a situation'), 'Different emphases do not by themselves establish disagreement over the warning’s meaning.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
