import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-recruitment-overview', 'artifact': 'episode', 'type': 'attribution', 'story': 'Moscow recruitment', 'quote': 'Anthropic, OpenAI, and Meta disrupting a Moscow software firm using Claude for deceptive Russian military recruitment'}


def check(ctx):
    q = ctx.find('russia', r'each detected and disrupted activity on our respective services')
    return ctx.fail('russia', q, 'The companies disrupted activity on their services, not the firm itself.') if q else ctx.need('russia', None, 'Check the object of the disruption.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
