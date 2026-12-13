import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-lean-percentage', 'artifact': 'takeaways', 'type': 'number', 'story': 'OpenAI math manuscripts', 'quote': 'only about 42 percent of top-line results carry Lean formalizations'}


def check(ctx):
    return ctx.require('openai2', r'The Lean library and formalization catalogue describe the available formal proofs', r'The repository has ~42% top-line results formalized')


if __name__ == '__main__':
    run_cli(CLAIM, check)
