import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e118-sticker-price-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'API costs and quotas', 'quote': 'Judging models by per-token sticker prices misses the real bill when a verbose model burns four times the tokens for negligible gain'}


def check(ctx):
    return ctx.need('claude', ctx.find('claude', r'Claude Fable 5\.2 grants \+0\.74 int for 4\.3×'), 'The purchasing judgment is subjective; the cited ratio is price, not a measured token-count ratio.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
