import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-hugging-face-role', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic pretraining policy', 'quote': "Hugging Face's Clement Delangue"}


def check(ctx):
    return ctx.require('anthropic', r'Hugging Face CEO Cl[eé]ment Delangue')


if __name__ == '__main__':
    run_cli(CLAIM, check)
