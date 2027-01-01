import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e144-engineering-trust', 'artifact': 'episode', 'type': 'opinion', 'story': 'Anthropic privacy', 'quote': 'engineering trust breaks when safeguards appear quietly only after outsiders inspect the disk'}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment; timing and causation are separate factual questions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
