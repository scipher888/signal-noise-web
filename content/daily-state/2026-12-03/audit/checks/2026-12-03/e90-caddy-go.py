import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-caddy-go', 'artifact': 'episode', 'type': 'comparison', 'story': 'Runtime compatibility', 'quote': "Ubuntu's default Caddy proxy lags behind Go 1.24"}


def check(ctx):
    return ctx.require('pqc2', r'Ubuntu.s default apt package installs Caddy 2\.6\.2 \(pre-Go 1\.24\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
