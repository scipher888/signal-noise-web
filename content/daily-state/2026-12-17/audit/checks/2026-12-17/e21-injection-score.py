import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-injection-score', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini Titanium', 'quote': "zero point three percent attack success on Gray Swan's Indirect Prompt Injection Benchmark two point zero"}


def check(ctx):
    q = ctx.find('gemini', r'Gray Swan[’\x27]s newly released Indirect Prompt Injection Benchmark 2\.0.*0\.3% attack success rate at 15 attempts')
    if q and ctx.art_has(r'at (?:15|fifteen) attempts|ASR@15'):
        return ctx.ok('gemini', q)
    return ctx.fail('gemini', q, 'Missing the 15-attempt qualifier.') if q else ctx.need('gemini', None, 'Verify the score and attempt budget.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
