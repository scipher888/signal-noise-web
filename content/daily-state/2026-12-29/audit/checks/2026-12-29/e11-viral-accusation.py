import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-viral-accusation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Foldseek and Claude', 'quote': 'Viral posts accused Anthropic of using Foldseek to patent discoveries while locking Steinegger out of Claude.'}


def check(ctx):
    return ctx.require('steinegger', r'The story has spread quickly on X', r'Some posts say Anthropic used Foldseek, filed a patent and then blocked its creator', note='Verifies the reported accusation, not its truth.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
