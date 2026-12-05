import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-archive-file-count', 'artifact': 'episode', 'type': 'number', 'story': 'Atlantic-CC', 'quote': 'To scale across over eight million archive files'}


def check(ctx):
    q = ctx.find('atlantic', r'To scale this to all of Common Crawl, we distilled the LLM into a fast cascade of three classifiers\s+and\s+ran it over (?P<count>[\d.]+)M WARCs')
    if not q:
        return ctx.need('atlantic', None, 'Find the WARC count in the scale-up description.')
    n = re.search(r'over ([\d.]+)M WARCs', q, re.I)
    return ctx.ok('atlantic', q) if float(n.group(1)) > 8 else ctx.fail('atlantic', q, 'Archive count is not above eight million.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
