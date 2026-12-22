import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-partners', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI Voyager', 'quote': 'partner program'}


def check(ctx):
    return ctx.require('openai', r'introducing OpenAI Voyager, a new program', r'To help partners achieve transformative results.{0,140}access to emerging AI capabilities')


if __name__ == '__main__':
    run_cli(CLAIM, check)
