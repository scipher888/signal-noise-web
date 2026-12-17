import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-scores', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini Titanium', 'quote': "Google reports Titanium scored ninety-two point two percent pass at one on SEC-bench Pro, ninety-nine point two percent on SRE-Bench, and zero point three percent attack success on Gray Swan's Indirect Prompt Injection Benchmark two point zero"}


def check(ctx):
    q = ctx.find('gemini', r'Indirect Prompt Injection Benchmark 2\.0.*0\.3% attack success rate at 15 attempts')
    return ctx.fail('gemini', q, 'The injection result is specifically ASR at 15 attempts, not an unqualified attack success rate.') if q else ctx.need('gemini', None, 'Verify all three scores and their metrics.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
