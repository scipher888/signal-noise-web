import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-pshs04-post', 'artifact': 'episode', 'type': 'attribution', 'story': 'Riemann eight K and Qwen', 'quote': 'a viral X post by pshs04'}


def check(ctx):
    return ctx.need('pshs04', ctx.find('pshs04', r'@pshs04: TL;DR'), 'The post and author are supplied, but its reach is not.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
