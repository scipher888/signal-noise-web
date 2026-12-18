import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-null-results', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Conjectures', 'quote': 'requiring labs to publish null results within six months'}


def check(ctx):
    return ctx.support_or_contradict('claude', r'grantees must publish.*null results.*within six months', r'we ask that grantees share their results publicly—including null results—within six months', 'Anthropic asks for public sharing; the announcement does not say publication is mandatory.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
