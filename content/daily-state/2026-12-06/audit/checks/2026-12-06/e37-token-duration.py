import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-token-duration', 'artifact': 'episode', 'type': 'number', 'story': 'Agent security', 'quote': 'spent two weeks trying to steal Amazon Bedrock tokens'}


def check(ctx):
    return ctx.support_or_contradict('kelvin2070156', r'对方用两周时间试图窃取 Amazon Bedrock 令牌', r'对方用大约两周时间试图窃取 Amazon Bedrock 令牌', 'The source gives approximately two weeks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
