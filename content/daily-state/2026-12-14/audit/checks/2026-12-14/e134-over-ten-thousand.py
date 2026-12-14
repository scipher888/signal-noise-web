import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e134-over-ten-thousand', 'artifact': 'episode', 'type': 'number', 'story': 'Astra usage limits', 'quote': 'over ten thousand dollars a month in effective API compute'}


def check(ctx):
    q = ctx.find('semianalysis_', r'usage limit is now worth \$[\d,]+ a month of GPT-6\.3 Astra at API prices')
    if not q:
        return ctx.need('semianalysis_', None, 'No matching monthly API-price equivalent.')
    m = re.search(r'\$([\d,]+) a month', q, re.I)
    if not m:
        return ctx.need('semianalysis_', q, 'Monthly amount not parseable.')
    return ctx.ok('semianalysis_', q, 'Usage cap valued at API prices, not an API credit.') if int(m.group(1).replace(',', '')) > 10000 else ctx.fail('semianalysis_', q, 'Amount does not exceed $10,000 per month.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
