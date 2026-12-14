import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-audit-sample', 'artifact': 'episode', 'type': 'number', 'story': 'AI math synthesis', 'quote': "Jim Woodcock's arXiv audit of forty-five declarations from Anthropic's Lean formalization of Fermat's Last Theorem"}


def check(ctx):
    return ctx.require('ai', r'Authors:Jim Woodcock', r'arXiv:2612\.17398', r'semantic-fidelity audit of selected declarations from Anthropic.s Lean formalisation of Fermat.s Last Theorem', r'All 45 cases in the frozen primary record')


if __name__ == '__main__':
    run_cli(CLAIM, check)
