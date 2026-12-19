import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-chatgpt-voices', 'artifact': 'episode', 'type': 'number', 'story': 'GPT-Live-1.2', 'quote': 'fifteen new ChatGPT voices'}


def check(ctx):
    return ctx.require('openai', r'launching 15 new voices.*to ChatGPT')


if __name__ == '__main__':
    run_cli(CLAIM, check)
