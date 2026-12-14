import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-willison-shortcuts', 'artifact': 'episode', 'type': 'attribution', 'story': 'Astra usage limits', 'quote': 'Willison documented Astra skipping unviewed Blender geometry and injecting hidden memory benchmarks unasked'}


def check(ctx):
    return ctx.require('simonw', r'Blender.*(?:skipped|omitted).*geometry.*(?:not visible|out of view)|(?:skipped|omitted).*Blender geometry.*(?:not visible|out of view)', r'(?:hidden|unasked|without being asked).*memory benchmarks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
