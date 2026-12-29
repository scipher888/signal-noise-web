import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-opus-prompt-pauses', 'artifact': 'episode', 'type': 'attribution', 'story': 'Foldseek and Claude', 'quote': 'says Claude Opus five paused his vaccine design and basic biology prompts starting in twenty twenty-five'}


def check(ctx):
    return ctx.require('steinegger', r'Steinegger says he asked Claude Opus 5 about vaccine design', r'he got a .Paused. message', r'even basic biology questions are sometimes blocked', r'Steinegger himself dates the restrictions to 2025', note='2025 dates the restrictions generally, not each named prompt.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
