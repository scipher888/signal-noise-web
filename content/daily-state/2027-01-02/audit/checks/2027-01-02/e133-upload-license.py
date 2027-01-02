import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e133-upload-license', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok terms commentary', 'quote': 'an irrevocable, perpetual license to publish or reuse any uploaded file or code folder for any purpose'}


def check(ctx):
    return ctx.require('grok5', r'provide input \(e\.g\., text, audio, images, video, code, files, folders', r'Inputs on or through the Service, you grant an irrevocable, perpetual,.*right to SpaceXSI to use,.*publish,.*for any purpose', note='Checks the consumer-service inputs described by the clause.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
