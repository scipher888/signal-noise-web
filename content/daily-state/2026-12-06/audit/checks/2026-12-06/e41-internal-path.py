import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-internal-path', 'artifact': 'episode', 'type': 'comparison', 'story': 'Lab security', 'quote': 'the easiest path is inside AI labs themselves'}


def check(ctx):
    return ctx.require('framing', r'(?:easiest|least resistance).*inside AI labs', note='No supplied source ranks this path against alternatives.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
