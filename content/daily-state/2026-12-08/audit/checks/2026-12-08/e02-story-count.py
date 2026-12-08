import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-story-count', 'artifact': 'episode', 'type': 'number', 'story': 'Introduction', 'quote': "Today's big study and two developer releases"}


def check(ctx):
    return ctx.require('framing', r'STORY: Anthropic RCT on 400 social scientists', r'STORY: Cohere releases Apache 2\.0 Transcribe 2 and Nano', r'STORY: Hono v5 ships half-size ESM framework', note='One study and two releases; big is editorial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
