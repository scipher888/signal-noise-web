import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-matt-brown-results', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ergo', 'quote': 'Matt Brown reported it ran roughly twice as fast as Opus 4.8 on a small three-run case and logged zero refusals on a separate private set'}


def check(ctx):
    return ctx.require('nmatt0', r'completed in about half the time as Opus 4\.8\.\s*\(n=3\)', r'In my larger private benchmark set, Ergo did extremely well and had ZERO refusals', note='The snapshot identifies @nmatt0 as Matt Brown; these are self-reported results from distinct sets.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
