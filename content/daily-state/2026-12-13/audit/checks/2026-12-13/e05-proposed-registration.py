import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-proposed-registration', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'lawmakers proposed user registries for public model hubs'}


def check(ctx):
    return ctx.require('impidev', r'Representatives Josh Gottheimer.*John Moolenaar.*announced the TRACE Act', r'named Hugging Face and GitHub as platforms that would have to register users of covered models and tools')


if __name__ == '__main__':
    run_cli(CLAIM, check)
