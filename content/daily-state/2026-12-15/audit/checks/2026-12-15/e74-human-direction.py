import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-human-direction', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Human Understanding', 'quote': 'under human direction'}


def check(ctx):
    return ctx.require('openai2', r'keep research under human direction', note='OpenAI applies this qualifier to research; it is not a direct quote from the commentator.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
