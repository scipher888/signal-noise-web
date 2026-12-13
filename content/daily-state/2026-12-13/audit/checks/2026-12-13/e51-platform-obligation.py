import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-platform-obligation', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'The draft bill would require GitHub and Hugging Face to register users of covered models tied to foreign entities of concern'}


def check(ctx):
    return ctx.require('impidev', r'named Hugging Face and GitHub as platforms that would have to register users of covered models and tools', r'imported definition of a foreign entity of concern', r'Under the published draft, qualifying foundation models can enter scope through a Commerce-set parameter threshold or designation')


if __name__ == '__main__':
    run_cli(CLAIM, check)
