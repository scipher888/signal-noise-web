import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-platform-access', 'artifact': 'episode', 'type': 'qualifier', 'story': 'TRACE Act', 'quote': 'a separate fight erupted over who can pull open weights down from platforms like it'}


def check(ctx):
    return ctx.require('impidev', r'named Hugging Face and GitHub as platforms that would have to register users of covered models and tools', r'For open-model users, the practical question is access to the models they already use')


if __name__ == '__main__':
    run_cli(CLAIM, check)
