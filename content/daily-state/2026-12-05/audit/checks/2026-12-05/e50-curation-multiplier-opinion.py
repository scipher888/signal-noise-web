import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-curation-multiplier-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Atlantic-CC', 'quote': 'smarter curation clearly multiplies usable data on the same web crawl'}


def check(ctx):
    return ctx.need('michaelryan207', ctx.find('michaelryan207', r'much more data, at much higher quality'), 'The supplied post gives an author assessment but no same-crawl baseline, multiplier, or definition of usable.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
