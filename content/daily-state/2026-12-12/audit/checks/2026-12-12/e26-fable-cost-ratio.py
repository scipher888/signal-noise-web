import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-fable-cost-ratio', 'artifact': 'episode', 'type': 'comparison', 'story': 'Astra benchmarks', 'quote': 'over four times cheaper than Fable 5.2 at twenty-six dollars and fifty-four cents'}


def check(ctx):
    q = ctx.find('gpt2', r'GPT-6\.3 Astra costs \$6\.13 per Intelligence Index task at max effort, against \$26\.54 for Claude Fable 5\.2')
    if not q:
        return ctx.need('gpt2', None, 'Verify the two max-effort costs.')
    a, b = re.findall(r'\$(\d+\.\d{2})', q)[:2]
    return ctx.ok('gpt2', q) if float(b) > 4 * float(a) else ctx.fail('gpt2', q, 'The ratio must exceed four.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
