import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-aa-cost-number', 'artifact': 'takeaways', 'type': 'number', 'story': 'Astra benchmarks', 'quote': 'over four times lower cost per task'}


def check(ctx):
    q = ctx.find('gpt2', r'GPT-6\.3 Astra costs \$6\.13 per Intelligence Index task at max effort, against \$26\.54 for Claude Fable 5\.2')
    if not q:
        return ctx.need('gpt2', None, 'Verify the per-task amounts.')
    a, b = re.findall(r'\$(\d+\.\d{2})', q)[:2]
    return ctx.ok('gpt2', q, f'Fable-to-Astra cost ratio: {float(b) / float(a):.2f}.') if float(b) > 4 * float(a) else ctx.fail('gpt2', q, 'The ratio does not exceed four.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
