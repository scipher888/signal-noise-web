import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-bewildered-tone', 'artifact': 'episode', 'type': 'opinion', 'story': 'Reaction on X', 'quote': "Cloudflare's CEO initially sounded bewildered"}


def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'CEO of Cloudflare said he was confused'), 'The account reports confusion; how he sounded is a tone judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
