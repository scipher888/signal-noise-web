import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-container', 'artifact': 'episode', 'type': 'qualifier', 'story': 'OpenAI cryo-EM benchmark', 'quote': 'Inside an isolated container'}


def check(ctx):
    return ctx.require('openai', r'It is launched in an isolated container with no internet access')


if __name__ == '__main__':
    run_cli(CLAIM, check)
