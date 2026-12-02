# Release licensing

## II PRO code and documentation

[0BSD](../LICENSE) covers the II PRO-owned code, tests, configuration and documentation in this public checkout, including the Courier MVP. It permits personal and commercial use, modification and redistribution without requiring attribution. Permissions already granted with earlier releases remain valid.

## Included third-party components

The bundled UI contains React 19.3.1, React DOM 19.3.1 and Scheduler 0.28.0 under the MIT License. Commercial use is permitted. If you redistribute the UI bundle, keep the applicable copyright and license notices in [THIRD_PARTY_NOTICES.txt](../ui/THIRD_PARTY_NOTICES.txt). Dependencies installed separately from lockfiles retain their upstream terms. The standalone Courier MVP uses only Python's standard library and ships no bundled third-party code.

## Package contents

The public Alpha ships the II PRO adapter and its integrity manifest. The external Sign in with ChatGPT DevKit source, compiled runtime and upstream tests are absent. Studio and Courier work locally. The public package contains no Docker images, model weights, private research artifacts or credentials.
