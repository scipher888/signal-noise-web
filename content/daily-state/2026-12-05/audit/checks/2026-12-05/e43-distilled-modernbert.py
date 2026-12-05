import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-distilled-modernbert', 'artifact': 'episode', 'type': 'attribution', 'story': 'Atlantic-CC', 'quote': 'they distilled that curator into a three-stage cascade ending in a sixty-eight million parameter ModernBERT model'}


def check(ctx):
    return ctx.require('atlantic', r'distilled the LLM into a fast cascade of three classifiers', r'Classifiers:\s*fastText\s*→\s*pooled transformer\s*→\s*ModernBERT', r'(?:68M[- ]parameter ModernBERT|ModernBERT[^\n]{0,30}68M parameters)', note='The source names the final classifier but does not give its parameter count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
