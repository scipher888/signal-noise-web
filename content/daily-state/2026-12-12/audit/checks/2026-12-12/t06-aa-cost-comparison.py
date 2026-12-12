import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-aa-cost-comparison', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Astra benchmarks', 'quote': 'for over four times lower cost per task'}


def check(ctx):
    q = ctx.find('gpt2', r'GPT-6\.3 Astra costs \$6\.13 per Intelligence Index task at max effort, against \$26\.54 for Claude Fable 5\.2')
    if not q:
        return ctx.need('gpt2', None, 'Verify both per-task costs for the index comparison.')
    a, b = re.findall(r'\$(\d+\.\d{2})', q)[:2]
    return ctx.ok('gpt2', q) if float(b) > 4 * float(a) else ctx.fail('gpt2', q, 'Fable’s cost must be more than four times Astra’s.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
