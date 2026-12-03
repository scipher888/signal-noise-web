import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-electron-fetch', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Runtime compatibility', 'quote': "Electron apps using Node's fetch bypass Chromium's post-quantum networking"}


def check(ctx):
    return ctx.require('pqc2', r'Main-process Node fetch\(\) bypasses Chromium BoringSSL', r'Chromium 134\+.*net\.fetch\(\)', note='The bypass is documented for main-process Node fetch, as distinct from Chromium net.fetch.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
