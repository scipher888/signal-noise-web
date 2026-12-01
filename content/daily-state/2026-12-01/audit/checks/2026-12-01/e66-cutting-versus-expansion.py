import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-cutting-versus-expansion', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI and Expansion', 'quote': 'cost-cutting is single-player while expansion requires multiplayer coordination'}


def check(ctx):
    return ctx.require('emollick', r'cutting costs is a single player move, but doing more needs agents that know when and who to bring in', note='The X reply paraphrases Mollick’s distinction between automation and expansion.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
