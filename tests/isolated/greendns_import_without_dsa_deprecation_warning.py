__test__ = False

if __name__ == '__main__':
    import warnings
    try:
        import cryptography  # noqa: F401
    except ImportError:
        print('skip:requires cryptography')
    else:
        # cryptography 51 deprecated DSA and dnspython touches the DSA classes
        # on import; CryptographyDeprecationWarning is a UserWarning.
        warnings.simplefilter('error', UserWarning)
        import eventlet.support.greendns  # noqa: F401
        print('pass')
