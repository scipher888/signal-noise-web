import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-chart-relative-increase', 'artifact': 'episode', 'type': 'comparison', 'story': 'Grok claims', 'quote': 'a sixty-five percent jump over Grok four point seven'}


def check(ctx):
    return ctx.require('spacex', r'Grok 4\.8 scores 56\.8, up from 34\.4 for Grok 4\.7', note='These chart values yield approximately 65%, not a verified real-world gain.') if round((56.8 / 34.4 - 1) * 100) == 65 else ctx.need('spacex', None, 'Check the percentage calculation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
