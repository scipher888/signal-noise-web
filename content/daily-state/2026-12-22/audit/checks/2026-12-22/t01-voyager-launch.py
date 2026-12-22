import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-voyager-launch', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'OpenAI Voyager', 'quote': 'OpenAI launched its application-based Voyager partner program with GPT-Ada'}


def check(ctx):
    return ctx.require('openai', r'introducing OpenAI Voyager', r'first model we.re making available through Voyager is GPT-Ada', r'grant access to partners on specific use cases', r'Register your interest', note='Registration of interest and selective access, not unrestricted signup.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
