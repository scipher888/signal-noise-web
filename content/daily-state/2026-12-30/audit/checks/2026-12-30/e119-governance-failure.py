import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e119-governance-failure', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeepMind intrusion', 'quote': 'Until labs treat testing sandboxes like production vaults, ambiguity around what left the building is a governance failure'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'does not state weights were confirmed safe or stolen'), 'Normative judgment about testing controls and disclosure.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
