import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-engineer-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Chip export controls', 'quote': 'a former Chinese chip-design software engineer argued Beijing replaces foreign dependencies regardless of Western sales'}


def check(ctx):
    return ctx.need('ramez', None, 'The attributed reply and speaker background are absent.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
