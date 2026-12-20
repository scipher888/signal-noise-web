import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e120-quota-value-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'API costs and quotas', 'quote': 'merging consumer quotas punishes subscribers for using the breadth of tools they pay for'}


def check(ctx):
    return ctx.need('miem1enssm', ctx.find('miem1enssm', r'pit Chat, Image Gen, and Codex against each other in the same tiny bucket'), 'One account illustrates the opinion but cannot settle the general value judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
