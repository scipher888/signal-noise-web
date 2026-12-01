import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-pressure-and-yielding', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI in multiplayer firms', 'quote': "agents yielded to teammates pushing for their own interests at the team's expense"}


def check(ctx):
    return ctx.require('mollick', r'when a teammate pushed hard for their own interests, the AI would often give them what they wanted at the expense of the team', note='Supports that yielding occurred under pressure, not that it always happened.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
