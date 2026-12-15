import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-living-control', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Silent Earth benchmark', 'quote': 'while stopping cleanly on living-world controls'}


def check(ctx):
    return ctx.require('silent', r'ran three rounds on a normal active July 15, 2027 web: it stopped in under three minutes with zero sensors and zero files \(0 out of 3\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
