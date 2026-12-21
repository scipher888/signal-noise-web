import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-token-count', 'artifact': 'episode', 'type': 'number', 'story': 'Weight-space programming', 'quote': 'mostly rescale one or two formatting or end-of-turn tokens'}


def check(ctx):
    q = ctx.find('weight', r'WSP gains come mostly from rescaling the embeddings of one or two tokens, typically the end-of-turn token or the tokens that form the answer tags')
    return ctx.fail('weight', q, 'One or two is the number of token embeddings implicated in most gains, not a characterization of most edits.') if q else ctx.need('weight', None, 'Verify what the token count describes.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
