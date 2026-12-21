import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-acquisition', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeClaude backlash', 'quote': 'whose company Nvidia is in the process of acquiring'}


def check(ctx):
    return ctx.require('anthropic', r'Hugging Face CEO Cl[eé]ment Delangue', r'Nvidia is in the process of acquiring Hugging Face')


if __name__ == '__main__':
    run_cli(CLAIM, check)
