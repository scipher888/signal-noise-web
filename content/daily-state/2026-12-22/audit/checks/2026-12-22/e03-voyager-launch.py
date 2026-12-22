import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-voyager-launch', 'artifact': 'episode', 'type': 'attribution', 'story': 'Voyager', 'quote': 'OpenAI launching its gated Voyager program with GPT-Ada'}


def check(ctx):
    return ctx.require('openai', r'introducing OpenAI Voyager', r'first model we.re making available through Voyager is GPT-Ada', r'grant access to partners on specific use cases')


if __name__ == '__main__':
    run_cli(CLAIM, check)
