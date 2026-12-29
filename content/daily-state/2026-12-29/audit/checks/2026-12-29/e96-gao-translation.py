import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-gao-translation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed', 'quote': 'Fred Gao translated a year-end essay by DeepSeek engineer Liu Shengyu'}


def check(ctx):
    return ctx.require('snowden2', r'Fred Gao', r'year-end essay, DeepSeek engineer Liu Shengyu', r'Below is the English version of his essay I made with the help of AI', note='The translation was AI-assisted.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
