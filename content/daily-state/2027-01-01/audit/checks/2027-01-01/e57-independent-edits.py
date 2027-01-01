import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-independent-edits', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'subsequent turns also uploaded independent edits via seven-day local checkpoints'}


def check(ctx):
    return ctx.require('chatgpt', r'Because seven-day checkpoints drive between_turn_diff, independent edits.*are bundled automatically on later turns', r'Every turn triggered an upload')


if __name__ == '__main__':
    run_cli(CLAIM, check)
