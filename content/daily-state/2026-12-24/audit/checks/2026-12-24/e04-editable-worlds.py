import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-editable-worlds', 'artifact': 'episode', 'type': 'attribution', 'story': 'GPT-Ada showcase', 'quote': "OpenAI showcasing GPT-Ada's editable 3D animation worlds"}


def check(ctx):
    return ctx.require('openai', r'GPT[‑-]Ada, a model that can write code and use professional 3D tools', r'artists can edit each of these elements independently')


if __name__ == '__main__':
    run_cli(CLAIM, check)
