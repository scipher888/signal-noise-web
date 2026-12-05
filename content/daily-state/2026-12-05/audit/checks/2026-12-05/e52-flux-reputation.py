import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-flux-reputation', 'artifact': 'episode', 'type': 'qualifier', 'story': 'FLUNG 8B', 'quote': 'known for Flux image models'}


def check(ctx):
    return ctx.need('bfl', ctx.find('bfl', r'FLUX 3 Image Max'), 'The product listing shows the image-model association but does not establish reputation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
