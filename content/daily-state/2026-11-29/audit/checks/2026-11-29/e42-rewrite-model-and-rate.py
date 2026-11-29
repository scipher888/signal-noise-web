import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-rewrite-model-and-rate', 'artifact': 'episode', 'type': 'number', 'story': 'AISI monitor study', 'quote': 'Using GPT-5.6 Sol to rewrite completed attack transcripts step by step so they looked benign pushed the miss rate to 18.7 percent after fifty rewrites'}


def check(ctx):
    return ctx.require('uk2', r'Transcript editing:.*rewrite completed attack transcripts after the fact, so that they look less suspicious', r'transcript editing attacks rose from 0\.3% to 18\.7% after 50 rewrites per transcript', r'(?:GPT-5\.6 Sol.*(?:edit|rewrite)|(?:edit|rewrite).*GPT-5\.6 Sol)', note='Naming Sol in a list of proxy models does not establish its editing role.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
