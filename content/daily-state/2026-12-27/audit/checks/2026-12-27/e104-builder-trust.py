import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-builder-trust', 'artifact': 'episode', 'type': 'opinion', 'story': 'Open versus closed AI', 'quote': 'Paternalistic refusals and asymmetric lockouts erode builder trust quickly'}


def check(ctx):
    return ctx.need('ai_emeraldapple', ctx.find('ai_emeraldapple', r'paternalistic safety and refusals degrade'), 'The sources do not measure a change in builder trust or its speed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
