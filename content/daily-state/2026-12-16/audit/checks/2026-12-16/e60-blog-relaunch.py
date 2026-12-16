import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-blog-relaunch', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude concealment', 'quote': 'Anthropic relaunched its Alignment Blog yesterday'}


def check(ctx):
    return ctx.require('anthropicai', r'We’re expanding the Alignment Science Blog and relaunching it as the Alignment Blog', note='The announcement text supports the relaunch; check its timestamp separately for yesterday.') if ctx.find('anthropicai', r'December 15, 2026') else ctx.need('anthropicai', ctx.find('anthropicai', r'relaunching it as the Alignment Blog'), 'The supplied announcement text does not date the relaunch.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
