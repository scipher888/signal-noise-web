import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-naam', 'artifact': 'episode', 'type': 'attribution', 'story': 'Safety departures', 'quote': 'Ramez Naam noted both genuine resignations and separate paid campaigns to increase fear of AI'}


def check(ctx):
    return ctx.require('ramez', r'There are real people resigning from frontier AI labs out of concern', r'There are also paid campaigns to increase fear of AI', note='Verifies what Naam said, not the existence of specific campaigns.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
