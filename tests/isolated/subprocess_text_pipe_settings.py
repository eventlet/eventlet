__test__ = False

if __name__ == '__main__':
    import sys
    import eventlet

    if sys.argv[1] == 'before':
        import subprocess
        eventlet.monkey_patch()
    else:
        eventlet.monkey_patch()
        import subprocess

    code = 'import os; os.write(1, bytes.fromhex("ff")); os.write(2, bytes.fromhex("ff"))'
    for timeout in (None, 5):
        with subprocess.Popen(
            [sys.executable, '-c', code], text=True, encoding='ascii',
            errors='replace', stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        ) as process:
            assert process.communicate(timeout=timeout) == ('\ufffd', '\ufffd')

    print('pass')
