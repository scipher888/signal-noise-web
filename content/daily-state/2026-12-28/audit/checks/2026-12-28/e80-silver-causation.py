import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-silver-causation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': 'Sunday coverage in Kotaku and ZeroHedge prompted Nate Silver to ask White House AI czar David Sacks why he is not reining Anthropic in'}


def check(ctx):
    q = ctx.find('natesilver538', r'why aren.t you doing more to reign them in')
    if q:
        return ctx.fail('natesilver538', q, 'Silver’s question is documented, but attributing it to the two articles overstates the evidence; the post is identified as quoting Sacks.')
    return ctx.need('natesilver538', None, 'Verify the question and the claimed trigger separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
