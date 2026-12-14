import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e101-blender-geometry', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Astra usage limits', 'quote': 'skipping unviewed Blender geometry'}


def check(ctx):
    return ctx.require('simonw', r'Blender.*(?:skipped|omitted).*geometry.*(?:not visible|out of view)|(?:skipped|omitted).*Blender geometry.*(?:not visible|out of view)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
