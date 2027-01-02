import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-license-grant', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok terms', 'quote': 'grant the company an irrevocable, perpetual, transferable, sublicensable, royalty-free, worldwide license to use, modify, publish, and publicly display user inputs, including text, code, files, and folders, for any purpose'}


def check(ctx):
    return ctx.require('grok5', r'Inputs on or through the Service, you grant an irrevocable, perpetual, transferable, sublicensable, royalty-free, and worldwide right to SpaceXSI to use, copy, store, modify,.*publish,.*display in public forums,.*for any purpose', r'provide input \(e\.g\., text, audio, images, video, code, files, folders')


if __name__ == '__main__':
    run_cli(CLAIM, check)
