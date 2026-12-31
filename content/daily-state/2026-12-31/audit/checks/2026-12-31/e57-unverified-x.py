import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-unverified-x', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini breach', 'quote': 'Unverified X posts'}


def check(ctx):
    return ctx.require('liolio67671', r'Unverified rumor/speculation on X; presented strictly as discourse context, not fact', note='Supports the qualifier for this post; does not establish multiple posts.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
