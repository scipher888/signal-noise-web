import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-perplexity-report', 'artifact': 'episode', 'type': 'attribution', 'story': 'Agent security', 'quote': 'TechCrunch notes that Perplexity reported blocking an AI-powered attacker that spent two weeks trying to steal Amazon Bedrock tokens'}


def check(ctx):
    q = ctx.find('kelvin2070156', r'Perplexity 近日称自己挡住了一个自主攻击者，对方用大约两周时间试图窃取 Amazon Bedrock 令牌，但没有得手')
    if q:
        return ctx.fail('kelvin2070156', q, 'The secondary account preserves Perplexity’s attribution but says approximately two weeks, not an unqualified two weeks.')
    return ctx.need('kelvin2070156', None, 'Verify the attribution and duration in the original reporting.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
