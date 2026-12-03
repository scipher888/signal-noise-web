import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-builder-motivation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Public review', 'quote': 'builders stopped waiting for proofs they were not going to see and aimed coding agents straight at their own stacks to hunt down silent fallbacks'}


def check(ctx):
    return ctx.need('pqc2', ctx.find('pqc2', r'your own outbound client runtimes.*silently fall back to classical X25519'), 'The tool addresses fallback; the source does not establish builders’ prior behavior or motives.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
