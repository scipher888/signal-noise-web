import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-public-first-funding', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'Anthropic committed forty million dollars to the advocacy group Public First Action'}


def check(ctx):
    return ctx.require('impidev', r'The institutional connection runs through Public First Action, a bipartisan advocacy organization', r'Anthropic announced a \$20 million contribution to the organization', r'it announced another \$20 million, bringing its stated support to \$40 million')


if __name__ == '__main__':
    run_cli(CLAIM, check)
