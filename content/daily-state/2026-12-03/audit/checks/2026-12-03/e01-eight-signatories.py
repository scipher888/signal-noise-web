import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-eight-signatories', 'artifact': 'episode', 'type': 'number', 'story': 'Industry warning', 'quote': 'Eight fierce rivals'}


def check(ctx):
    q = ctx.find('anthropicai', r'Joint statement from ([^:]+?) on transition')
    if not q:
        return ctx.need('anthropicai', None, 'No signatory roster found.')
    roster = re.search(r'Joint statement from ([^:]+?) on transition', q, re.I).group(1)
    n = len(re.split(r',\s*(?:and\s+)?|\s+and\s+', roster))
    return ctx.ok('anthropicai', q, 'Eight signatories; fierceness is assessed separately.') if n == 8 else ctx.fail('anthropicai', q, 'Signatory count is not eight.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
