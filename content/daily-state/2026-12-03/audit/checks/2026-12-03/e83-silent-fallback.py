import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-silent-fallback', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Post-quantum audit tool', 'quote': 'older client runtimes silently fall back to classical encryption without throwing an error'}


def check(ctx):
    return ctx.require('pqc2', r'your own outbound client runtimes.*silently fall back to classical X25519', note='The author describes silent fallback to classical key exchange for the listed runtimes.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
