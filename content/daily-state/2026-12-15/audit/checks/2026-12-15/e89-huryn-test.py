import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-huryn-test', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepSeek Flash', 'quote': "developer Pawel Huryn's test of one hundred five replanted bugs across two repositories"}


def check(ctx):
    return ctx.require('pawelhuryn', r'@PawelHuryn: So I tested DeepSeek V4\.1 Flash 1214', r'2 repos, 105 replanted bugs', r'Independent developer and benchmark author')


if __name__ == '__main__':
    run_cli(CLAIM, check)
