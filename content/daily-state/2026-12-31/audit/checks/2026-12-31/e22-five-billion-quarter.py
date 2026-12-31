import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-five-billion-quarter', 'artifact': 'episode', 'type': 'number', 'story': 'Grok distillation', 'quote': 'roughly five billion dollars last quarter'}


def check(ctx):
    return ctx.require('ric_rtp', r'Anthropic paid SpaceX about \$5 billion last quarter', r'share works out to roughly \$5 billion', note='Commentator estimate, not a separately disclosed payment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
