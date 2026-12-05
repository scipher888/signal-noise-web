import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-frontier-subset', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic model scaling', 'quote': 'most frontier Claude models this year'}


def check(ctx):
    q = ctx.find('anthropic', r'most of the Claude models Anthropic released this year, including ones that have pushed the frontier of capabilities')
    return ctx.fail('anthropic', q, 'Including frontier models does not establish most frontier models.') if q else ctx.need('anthropic', None, 'Verify population qualifier.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
