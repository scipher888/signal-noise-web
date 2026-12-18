import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-audit-byline', 'artifact': 'episode', 'type': 'attribution', 'story': 'Benchmark audit', 'quote': 'evals engineers Hamel Husain and Antaripa Saha published an audit titled Lies, Damned Lies, and AI Benchmarks'}


def check(ctx):
    return ctx.require('gpt63', r'Lies, Damned Lies, and AI Benchmarks', r'Authors\s+Hamel Husain\s+Antaripa Saha', r'Published\s+December 17, 2026', note='Verifies the byline and title; the snapshots explicitly identify Husain, but not Saha, as an evals engineer.') if ctx.find('hamelhusain', r'AI evals engineer and co-author') else ctx.need('gpt63', None, 'Need professional-role evidence in addition to the byline.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
