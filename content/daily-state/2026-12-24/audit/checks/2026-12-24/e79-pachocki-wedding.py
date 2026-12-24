import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-pachocki-wedding', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM-1 retrospective', 'quote': 'held a wedding inside a custom 3D game attended by Chief Scientist Jakub Pachocki'}


def check(ctx):
    return ctx.require('openai22', r'built out a 3D multiplayer game with custom graphics and physics engines', r'Players attended the wedding at a virtual lake', r'Jakub Pachocki, OpenAI’s Chief Scientist, at the EIM-1 agents’ wedding')


if __name__ == '__main__':
    run_cli(CLAIM, check)
