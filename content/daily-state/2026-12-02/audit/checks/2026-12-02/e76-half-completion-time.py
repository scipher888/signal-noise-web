import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-half-completion-time', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ergo', 'quote': 'ran roughly twice as fast as Opus 4.8 on a small three-run case'}


def check(ctx):
    return ctx.require('nmatt0', r'simple unscientific test case it completed in about half the time as Opus 4\.8\.\s*\(n=3\)', note='This compares elapsed time on one case, not general throughput.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
