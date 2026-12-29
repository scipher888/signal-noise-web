import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-the-bad-guys', 'artifact': 'episode', 'type': 'quote', 'story': 'Open versus closed', 'quote': 'the bad guys'}


def check(ctx):
    return ctx.require('ezradulis', r'Edward Snowden.*OpenAI\s*(?:&amp;|&)\s*Anthropic "are the bad guys"')


if __name__ == '__main__':
    run_cli(CLAIM, check)
