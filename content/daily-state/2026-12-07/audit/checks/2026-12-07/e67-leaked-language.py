import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-leaked-language', 'artifact': 'episode', 'type': 'attribution', 'story': 'Frontier AI regulation', 'quote': "he also admitted his team turned Anthropic's framework into a leaked federal draft with overly broad preemption that he never read himself"}


def check(ctx):
    return ctx.require('darioamodei', r'Anthropic introduced its Advanced AI Framework \(AAIF\)', r'federal .*bill.* that you saw leaked a couple months ago was simply an attempt to turn the AAIF into legislative language', r'I told the team to go ahead', r'the text was too broad on preemption', r'I didn’t actually read it myself', note='Draft legislative language, not a complete bill.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
