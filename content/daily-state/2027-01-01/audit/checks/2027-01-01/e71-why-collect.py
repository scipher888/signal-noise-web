import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-why-collect', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'questioned why raw unredacted diffs were collected under analytics at all'}


def check(ctx):
    return ctx.require('chatgpt2', r'why collect raw Git diffs, including unrelated uncommitted changes and potentially sensitive credentials\?', r'What analytical purpose requires the actual file contents\?')


if __name__ == '__main__':
    run_cli(CLAIM, check)
