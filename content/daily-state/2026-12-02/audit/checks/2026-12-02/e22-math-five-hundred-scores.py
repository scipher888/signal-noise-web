import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-math-five-hundred-scores', 'artifact': 'episode', 'type': 'number', 'story': 'PocketRL', 'quote': 'raised a Qwen 2.5 Math 7B model from thirty point two percent to seventy-nine point nine percent on MATH-500'}


def check(ctx):
    return ctx.require('singularityhack', r'PocketRL-7B \(new\) vs base Qwen2\.5-Math-7B \(old\)', r'MATH-500:\s*79\.9%\s+vs\s+30\.2%', note='These are the new-versus-base figures in the Grok reply.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
