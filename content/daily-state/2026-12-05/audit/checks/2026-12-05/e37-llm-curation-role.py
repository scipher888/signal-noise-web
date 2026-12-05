import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-llm-curation-role', 'artifact': 'episode', 'type': 'comparison', 'story': 'Atlantic-CC', 'quote': 'Instead of cheap heuristic rules, a language model guided by a natural-language spec cleans pages and discards junk'}


def check(ctx):
    q = ctx.find('michaelryan207', r'distilling into a custom Resiliparse for extraction \(GC Cascade\) rather than using an LLM in production')
    if q:
        return ctx.fail('michaelryan207', q, 'The spec-guided LLM guides curation, but the production dataset uses distilled extraction and classifiers, not direct LLM cleaning.')
    return ctx.need('atlantic', ctx.find('atlantic', r'curates with a strong LLM that follows a natural-language specification'), 'Verify the distinction between the curator and production pipeline.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
