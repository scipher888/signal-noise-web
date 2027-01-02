import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-minimum-build', 'artifact': 'episode', 'type': 'number', 'story': 'Ajax and Odysseus', 'quote': 'builds starting at five point eight gigabytes'}


def check(ctx):
    q = ctx.find('vishalsingh2972', r'The smallest GGUF version is just 5\.8 GB, plus a 350 MB adapter')
    return ctx.fail('vishalsingh2972', q, 'The stated size omits the adapter required for a complete build.') if q else ctx.need('vishalsingh2972', q, 'Check the total build size.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
